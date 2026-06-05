import sys

filepath = 'src/config/parameter.py'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the TikTok TTWID param logic
old_logic = '''
    async def __get_tt_wid_params_tiktok(self) -> dict:
        if tt_wid := await TtWidTikTok.get_tt_wid(
            self.logger,
            self.headers_params_tiktok,
            self.twc_tiktok
            or f"{TtWidTikTok.NAME}={
                self.cookie_dict_tiktok.get(TtWidTikTok.NAME, '')
                or self.get_cookie_value(
                    self.cookie_str_tiktok,
                    TtWidTikTok.NAME,
                )
            }",
            proxy=self.proxy_tiktok,
        ):
            self.logger.info(
                f"TikTok {TtWidTikTok.NAME} 请求值: {tt_wid[TtWidTikTok.NAME]}", False
            )
            return tt_wid
        return {}
'''

new_logic = '''
    async def __get_tt_wid_params_tiktok(self) -> dict:
        # Check if ttwid is already provided in the configured cookies to avoid "check not pass" from TikTok's anti-bot system
        existing_ttwid = self.cookie_dict_tiktok.get(TtWidTikTok.NAME, '') or self.get_cookie_value(self.cookie_str_tiktok, TtWidTikTok.NAME)
        if existing_ttwid:
            self.logger.info(f"TikTok {TtWidTikTok.NAME} 本地值: {existing_ttwid}", False)
            return {TtWidTikTok.NAME: existing_ttwid}
            
        if tt_wid := await TtWidTikTok.get_tt_wid(
            self.logger,
            self.headers_params_tiktok,
            self.twc_tiktok
            or f"{TtWidTikTok.NAME}={existing_ttwid}",
            proxy=self.proxy_tiktok,
        ):
            self.logger.info(
                f"TikTok {TtWidTikTok.NAME} 请求值: {tt_wid[TtWidTikTok.NAME]}", False
            )
            return tt_wid
        return {}
'''

modified = content.replace(old_logic.strip(), new_logic.strip())

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(modified)
print('Patched successfully!')
