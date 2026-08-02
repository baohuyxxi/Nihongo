import { useState } from "react";
import { HIRAGANA_BASIC, HIRAGANA_DAKUON, HIRAGANA_YOON } from "../mock/kana";

export default function useReadingMode() {
  const [options, setOptions] = useState({
    basic: true,
    dakuon: false,
    yoon: false,
  });

  const getList = () => {
    let list = [];
    if (options.basic) list = [...list, ...HIRAGANA_BASIC];
    if (options.dakuon) list = [...list, ...HIRAGANA_DAKUON];
    if (options.yoon) list = [...list, ...HIRAGANA_YOON];
    return list;
  };

  return {
    options,
    setOptions,
    list: getList(),
  };
}
