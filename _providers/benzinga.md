---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Benzinga Agentic Access
  operation_count: 79
  slug: benzinga-agentic-access
  summary_line: 79 operations · 8 acting
api_count: 6
apis:
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: 'Structured real-time and historical financial news from the Benzinga newsroom, with channel filters, removed-news deltas, and Why Is It Moving (WIIM) one-line explanations of price action, queried by '
  name: Benzinga Newsfeed & Why Is It Moving API
  phrasing_intents:
  - id: get-news
    intent: Get analyst reports and news
    question: Can I pull analyst reports for a stock published since a date?
  - id: get-removed-news
    intent: Get news items removed from the feed
    question: Which news items were removed from the feed recently?
  phrasing_ops: 2
  slug: benzinga-newsfeed-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: Trending-ticker rankings and per-ticker trend scores aggregated across time intervals from Benzinga audience activity.
  name: Benzinga Ticker Trends API
  phrasing_intents:
  - id: get-ticker-trend-data
    intent: Get trending data for stock tickers
    question: What are the NASDAQ tickers trending most right now?
  - id: get-ticker-trend-list-data
    intent: List trending tickers by score
    question: What securities are trending most right now?
  phrasing_ops: 2
  slug: benzinga-ticker-trends-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: Real-time and historical conference-call transcripts, audio, AI-generated summaries, and speaker data, fetched by call ID or filtered lists.
  name: Benzinga Earnings Call Transcripts API
  slug: benzinga-earnings-call-transcripts-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: Push delivery of Benzinga calendar, signal, and sentiment data to customer endpoints with filterable, resilient webhooks and a test-delivery endpoint.
  name: Benzinga Data Webhook Engine
  phrasing_intents:
  - id: get-webhook-test
    intent: Test a webhook endpoint
    question: How do I check that my webhook endpoint receives analyst report data?
  phrasing_ops: 1
  slug: benzinga-webhook-api
- baseURL: wss://api.benzinga.com
  baseurl_source: declared
  description: Real-time WebSocket streams over wss://api.benzinga.com for news, earnings, analyst ratings, consensus ratings, analyst insights, bulls/bears cases, and sentence-by-sentence earnings-call transcripts,
  name: Benzinga WebSocket Streaming API
  slug: benzinga-websocket-streaming-api
- description: 'Low-latency persistent TCP stream (tcp-v1.benzinga.io port 11337, optional TLS) delivering real-time news, option alerts, and market events as JSON messages, authenticated with username plus API key, '
  name: Benzinga TCP Streaming Service
  slug: benzinga-tcp-streaming-service
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The Analyst Insights API from Benzinga — 1 operation(s) for analyst insights.
  name: Benzinga Analyst Insights API
  phrasing_intents:
  - id: get-analyst-insights-v1
    intent: Get analyst research on securities
    question: What analyst research and recommendations exist on a stock?
  phrasing_ops: 1
  slug: benzinga-analyst-insights-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The Analyst Reports API from Benzinga — 1 operation(s) for analyst reports.
  name: Benzinga Analyst Reports API
  phrasing_intents:
  - id: get-analyst-reports-raw-text-data
    intent: Get full-text analyst research reports
    question: Can I read the full text of analyst research reports?
  phrasing_ops: 1
  slug: benzinga-analyst-reports-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The Block Trade API from Benzinga — 1 operation(s) for block trade.
  name: Benzinga Block Trade API
  phrasing_intents:
  - id: get-block-trade-v1
    intent: Get block trade data
    question: What unusually large trades have institutions been doing?
  phrasing_ops: 1
  slug: benzinga-block-trade-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The Bulls Say Bears Say API from Benzinga — 1 operation(s) for bulls say bears say.
  name: Benzinga Bulls Say Bears Say API
  phrasing_intents:
  - id: get-bulls-say-bears-say-v1
    intent: Get bull and bear cases for a stock
    question: What are the latest bullish and bearish arguments for a stock?
  phrasing_ops: 1
  slug: benzinga-bulls-say-bears-say-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The calls API from Benzinga — 2 operation(s) for calls.
  name: Benzinga Calls API
  phrasing_intents:
  - id: get-conference-calls
    intent: List conference calls
    question: Which conference calls have been completed for a stock?
  - id: delete-conference-call-by-id
    intent: Delete a conference call
    question: Can I delete a conference call?
  - id: get-conference-call-by-id
    intent: Get a conference call transcript
    question: Can I get the transcript of a specific call?
  - id: update-conference-call-by-id
    intent: Update a conference call
    question: Can I change the title or status of a call?
  phrasing_ops: 4
  slug: benzinga-calls-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  conformant_ops: 0
  description: The Channels API from Benzinga — 1 operation(s) for channels.
  name: Benzinga Channels API
  phrasing_intents:
  - id: get-channels
    intent: List news channels
    question: Which news channels can I filter news items by?
  phrasing_ops: 1
  slug: benzinga-channels-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The conference_calls API from Benzinga — 1 operation(s) for conference_calls.
  name: Benzinga Conference Calls API
  phrasing_intents:
  - id: get-conference-calls
    intent: Get scheduled conference calls
    question: When is a company's next earnings call scheduled?
  phrasing_ops: 1
  slug: benzinga-conference-calls-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The consensus_ratings API from Benzinga — 1 operation(s) for consensus_ratings.
  name: Benzinga Consensus Ratings API
  phrasing_intents:
  - id: get-consensus-ratings-v1
    intent: Get analyst consensus ratings for a stock
    question: What is the analyst consensus price target and rating distribution for a stock?
  phrasing_ops: 1
  slug: benzinga-consensus-ratings-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The Dividends API from Benzinga — 2 operation(s) for dividends.
  name: Benzinga Dividends API
  phrasing_intents:
  - id: get-dividends
    intent: List dividend events (v2.1)
    question: What dividends are scheduled for a given date?
  - id: get-dividends-v22
    intent: List dividend events with confirmed dates (v2.2)
    question: Which dividend dates are confirmed versus unconfirmed?
  phrasing_ops: 2
  slug: benzinga-dividends-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The earnings API from Benzinga — 1 operation(s) for earnings.
  name: Benzinga Earnings API
  phrasing_intents:
  - id: get-earnings
    intent: Get the earnings calendar
    question: When are the next earnings calls for a stock?
  phrasing_ops: 1
  slug: benzinga-earnings-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The economics API from Benzinga — 1 operation(s) for economics.
  name: Benzinga Economics API
  phrasing_intents:
  - id: get-economics
    intent: Get economic calendar data
    question: What was the latest US CPI number and how did it compare to consensus?
  phrasing_ops: 1
  slug: benzinga-economics-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The ERx Gaps API from Benzinga — 1 operation(s) for erx gaps.
  name: Benzinga ERx Gaps API
  phrasing_intents:
  - id: get-erx-gaps
    intent: Get earnings reaction gaps
    question: What price gaps happened after earnings announcements?
  phrasing_ops: 1
  slug: benzinga-erx-gaps-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The events API from Benzinga — 1 operation(s) for events.
  name: Benzinga Events API
  phrasing_intents:
  - id: get-events
    intent: Get corporate calendar events
    question: What investor meetings, conferences and special announcements are on the corporate calendar?
  phrasing_ops: 1
  slug: benzinga-events-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The fda API from Benzinga — 1 operation(s) for fda.
  name: Benzinga Fda API
  phrasing_intents:
  - id: get-fda
    intent: Get FDA approvals, trials and PDUFA dates
    question: Has the FDA approved any new drugs this week?
  phrasing_ops: 1
  slug: benzinga-fda-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The Fundamentals API from Benzinga — 20 operation(s) for fundamentals.
  name: Benzinga Fundamentals API
  phrasing_intents:
  - id: get-fundamentals-v21
    intent: Get enhanced financial fundamentals for securities
    question: Can I get the latest enhanced fundamentals for a stock, including ratios and company info, from the v2.1 endpoint?
  - id: get-alpha-beta-v21
    intent: Get a stock's alpha and beta
    question: How volatile is a stock compared with the market, and what is its alpha and beta?
  - id: get-asset-classification-v21
    intent: Get sector and industry classification for stocks
    question: What sector and industry is a stock in, according to the v2.1 classification?
  - id: get-company-v21
    intent: Get detailed company financial data
    question: Can I pull a company's key metrics and operational statistics from the v2.1 endpoint?
  - id: get-company-profile-v21
    intent: Get a company's profile and executives
    question: Who are the key executives of a company and where is it headquartered?
  - id: get-earning-ratios-v21
    intent: Get earnings ratios like P/E and EPS
    question: What is the P/E ratio and EPS for a stock, and can I get them from the v2.1 endpoint?
  - id: get-earnings-reports-v21
    intent: Get quarterly and annual earnings reports
    question: Can I pull a company's quarterly and annual earnings reports, including revenue and net income?
  - id: getApiV21FundamentalsFinancials
    intent: Get balance sheets, income and cash flow from v2.1
    question: Can I pull the balance sheet, income statement and cash flow data for a stock from the v2.1 endpoint?
  phrasing_ops: 20
  slug: benzinga-fundamentals-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The Government Trade Reports API from Benzinga — 1 operation(s) for government trade reports.
  name: Benzinga Government Trade Reports API
  phrasing_intents:
  - id: get-government-trade-reports
    intent: Get congressional trade disclosure reports
    question: What did members of Congress trade on a given day?
  phrasing_ops: 1
  slug: benzinga-government-trade-reports-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The Government Trades API from Benzinga — 1 operation(s) for government trades.
  name: Benzinga Government Trades API
  phrasing_intents:
  - id: get-government-trades
    intent: List members' stock trades
    question: Which members of Congress traded stocks on a given day?
  phrasing_ops: 1
  slug: benzinga-government-trades-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The guidance API from Benzinga — 1 operation(s) for guidance.
  name: Benzinga Guidance API
  phrasing_intents:
  - id: get-guidance
    intent: Get management guidance for a date range
    question: What EPS and revenue guidance did companies give for next quarter?
  phrasing_ops: 1
  slug: benzinga-guidance-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The Halt Resume API from Benzinga — 1 operation(s) for halt resume.
  name: Benzinga Halt Resume API
  phrasing_intents:
  - id: get-halt-resume-v1
    intent: Get trading halt and resume data
    question: Which stocks were halted or resumed trading today?
  phrasing_ops: 1
  slug: benzinga-halt-resume-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The Insider Transaction API from Benzinga — 2 operation(s) for insider transaction.
  name: Benzinga Insider Transaction API
  phrasing_intents:
  - id: get-insider-transaction
    intent: List insider transactions from SEC filings
    question: How do I list insider purchases and sales from SEC Form 4 filings?
  - id: get-insider-transaction-owner
    intent: Get information about insider owners
    question: Who are the officers and directors that file insider transactions?
  phrasing_ops: 2
  slug: benzinga-insider-transaction-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The ipos API from Benzinga — 2 operation(s) for ipos.
  name: Benzinga Ipos API
  phrasing_intents:
  - id: get-ipos-v21
    intent: List IPOs by date (v2.1)
    question: Which IPOs priced on a given date?
  - id: get-ipos-v2
    intent: List IPOs by date (v2)
    question: What IPOs are scheduled for a specific day?
  phrasing_ops: 2
  slug: benzinga-ipos-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The logos API from Benzinga — 2 operation(s) for logos.
  name: Benzinga Logos API
  phrasing_intents:
  - id: logo-bulk-sync
    intent: Sync the full logo dataset
    question: How do I download every company logo at once?
  - id: get-search-logos
    intent: Get logos for specific securities
    question: How do I get the light and dark logos for a list of tickers?
  phrasing_ops: 2
  slug: benzinga-logos-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The ma API from Benzinga — 1 operation(s) for ma.
  name: Benzinga Ma API
  phrasing_intents:
  - id: get-ma
    intent: List mergers and acquisitions
    question: Has a company announced a merger or acquisition?
  phrasing_ops: 1
  slug: benzinga-ma-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The Market Data API from Benzinga — 3 operation(s) for market data.
  name: Benzinga Market Data API
  phrasing_intents:
  - id: get-movers
    intent: Get stocks that moved most in a session
    question: Which stocks moved the most in the regular session today?
  - id: get-short-interest
    intent: Get short interest data for stocks
    question: How short is a stock right now, and how many days to cover?
  - id: get-bars-v2
    intent: Get historical price bars for stocks
    question: What were the daily highs and lows for a stock last month?
  phrasing_ops: 3
  slug: benzinga-market-data-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The News Analytics API from Benzinga — 1 operation(s) for news analytics.
  name: Benzinga News Analytics API
  phrasing_intents:
  - id: get-newsquantified-data
    intent: Get quantitative news analytics
    question: How do I get sentiment scores and market impact for news about a stock?
  phrasing_ops: 1
  slug: benzinga-news-analytics-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The offerings API from Benzinga — 1 operation(s) for offerings.
  name: Benzinga Offerings API
  phrasing_intents:
  - id: get-offerings
    intent: Get secondary offering data
    question: What secondary offerings have companies announced recently?
  phrasing_ops: 1
  slug: benzinga-offerings-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The Option Activity API from Benzinga — 1 operation(s) for option activity.
  name: Benzinga Option Activity API
  phrasing_intents:
  - id: get-option-activity-v1
    intent: Get unusual options activity
    question: What unusual options trades have been reported today?
  phrasing_ops: 1
  slug: benzinga-option-activity-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The participants API from Benzinga — 1 operation(s) for participants.
  name: Benzinga Participants API
  phrasing_intents:
  - id: delete-participant-by-id
    intent: Delete a conference call participant
    question: Can I remove a speaker from a transcript participant list?
  - id: update-participant-by-id
    intent: Update a conference call participant
    question: Can I change a speaker's name or role in a transcript participant list?
  phrasing_ops: 2
  slug: benzinga-participants-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The QuoteDelayed API from Benzinga — 2 operation(s) for quotedelayed.
  name: Benzinga QuoteDelayed API
  phrasing_intents:
  - id: get-quote-delayed-v1
    intent: Get delayed quotes (v1)
    question: Can I get delayed quotes for a list of symbols using the v1 endpoint?
  - id: get-quote-delayed-v2
    intent: Get delayed quotes (v2)
    question: Which symbols can I request delayed quotes for on the v2 endpoint?
  phrasing_ops: 2
  slug: benzinga-quotedelayed-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The ratings_analysts API from Benzinga — 1 operation(s) for ratings_analysts.
  name: Benzinga Ratings Analysts API
  phrasing_intents:
  - id: get-ratings-analysts
    intent: List ratings analysts
    question: Which analysts provide ratings on the ratings calendar?
  phrasing_ops: 1
  slug: benzinga-ratings-analysts-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The ratings API from Benzinga — 1 operation(s) for ratings.
  name: Benzinga Ratings API
  phrasing_intents:
  - id: get-ratings
    intent: Get analyst ratings and price targets
    question: What upgrades, downgrades and price target changes have Wall Street analysts made?
  phrasing_ops: 1
  slug: benzinga-ratings-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The ratings_firms API from Benzinga — 1 operation(s) for ratings_firms.
  name: Benzinga Ratings Firms API
  phrasing_intents:
  - id: get-ratings-firms
    intent: List firms that issue analyst ratings
    question: Which brokerage firms issue analyst ratings?
  phrasing_ops: 1
  slug: benzinga-ratings-firms-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The removed API from Benzinga — 1 operation(s) for removed.
  name: Benzinga Removed API
  phrasing_intents:
  - id: get-removed
    intent: List removed calendar events
    question: Which earnings or conference calls were removed from the calendar?
  phrasing_ops: 1
  slug: benzinga-removed-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The splits API from Benzinga — 1 operation(s) for splits.
  name: Benzinga Splits API
  phrasing_intents:
  - id: get-splits
    intent: Get the stock splits calendar
    question: When will a company split its stock, and what's the ratio?
  phrasing_ops: 1
  slug: benzinga-splits-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The status API from Benzinga — 1 operation(s) for status.
  name: Benzinga Status API
  phrasing_intents:
  - id: query-status-view
    intent: Query the conference call status view
    question: What is the status of the conference call transcripts?
  - id: postApiV1TranscriptsStatus
    intent: Query the conference call status view (POST)
    question: Can I POST a JSON body to the transcripts status view?
  phrasing_ops: 2
  slug: benzinga-status-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The summaries API from Benzinga — 2 operation(s) for summaries.
  name: Benzinga Summaries API
  phrasing_intents:
  - id: get-summaries
    intent: List conference call summaries
    question: Can I get summaries of conference calls for a stock?
  - id: get-summary-by-call-id
    intent: Get a conference call summary
    question: What does a specific call summary say?
  - id: update-summary-by-call-id
    intent: Update a conference call summary
    question: Can I change the language or summary text of a call?
  phrasing_ops: 3
  slug: benzinga-summaries-api
- baseURL: https://api.benzinga.com
  baseurl_source: declared
  description: The transcripts API from Benzinga — 2 operation(s) for transcripts.
  name: Benzinga Transcripts API
  phrasing_intents:
  - id: delete-transcript-segments-by-id
    intent: Delete a segment from a conference call transcript
    question: How do I remove a single segment from a call transcript?
  - id: update-transcript-segments-by-id
    intent: Edit a segment of a conference call transcript
    question: How do I fix the speaker or text in one segment of a call transcript?
  - id: update-transcript-speaker
    intent: Rename a speaker across a transcript
    question: How do I rename a speaker so their name shows up everywhere in a transcript?
  phrasing_ops: 3
  slug: benzinga-transcripts-api
artifact_total: 143
asyncapis:
- description: 'WebSocket API providing real-time analyst insights for specific ticker symbols. **Authentication** - Clients must provide their API token as a query parameter: ``` wss://api.benzinga.com/api/v1/analys'
  name: Benzinga Analyst Insights WebSocket Stream
  slug: benzinga-analyst-insights-stream-asyncapi
- description: 'WebSocket API providing real-time bull and bear case scenarios for securities. **Authentication** - Clients must provide their API token as a query parameter: ``` wss://api.benzinga.com/api/v1/bulls_b'
  name: Benzinga Bulls/Bears Say WebSocket Stream
  slug: benzinga-bulls-bears-say-stream-asyncapi
- description: 'WebSocket API providing real-time calendar earnings data for specific ticker symbols. **Authentication** - Clients must provide their API token as a query parameter: ``` wss://api.benzinga.com/api/v2.'
  name: Benzinga Calendar Earnings WebSocket Stream
  slug: benzinga-calendar-earnings-stream-asyncapi
- description: 'WebSocket API providing real-time analyst ratings data for specific ticker symbols. **Authentication** - Clients must provide their API token as a query parameter: ``` wss://api.benzinga.com/api/v2.1/'
  name: Benzinga Calendar Ratings WebSocket Stream
  slug: benzinga-calendar-ratings-stream-asyncapi
- description: 'WebSocket API providing real-time consensus ratings data for specific ticker symbols. **Authentication** - Clients must provide their API token as a query parameter: ``` wss://api.benzinga.com/api/v1/'
  name: Benzinga Consensus Ratings WebSocket Stream
  slug: benzinga-consensus-ratings-stream-asyncapi
- description: 'Real-time streaming of Benzinga news articles and updates. **Authentication** - Clients must provide their API token as a query parameter: ``` wss://api.benzinga.com/api/v1/news/stream?token=YOUR_API_'
  name: Benzinga News Stream API
  slug: benzinga-news-stream-asyncapi
- description: 'WebSocket API that allows clients to subscribe to real-time earnings call transcripts. **Authentication** - Clients must provide their API token as a query parameter: ``` wss://api.benzinga.com/api/v1'
  name: Benzinga Transcripts WebSocket API
  slug: benzinga-transcripts-stream-asyncapi
- description: ''
  name: Benzinga Webhooks
  slug: benzinga-webhooks
collections:
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights API
  slug: open-benzinga-analyst-insights-api
- collection_type: open
  name: Raw Text Analyst Insights Analyst Reports API
  slug: open-benzinga-analyst-reports-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights Block Trade API
  slug: open-benzinga-block-trade-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights Bulls Say Bears Say API
  slug: open-benzinga-bulls-say-bears-say-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights calls API
  slug: open-benzinga-calls-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights Channels API
  slug: open-benzinga-channels-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights conference_calls API
  slug: open-benzinga-conference-calls-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights consensus_ratings API
  slug: open-benzinga-consensus-ratings-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights Dividends API
  slug: open-benzinga-dividends-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights earnings API
  slug: open-benzinga-earnings-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights Earnings Call Transcripts API
  slug: open-benzinga-earnings-call-transcripts-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights economics API
  slug: open-benzinga-economics-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights ERx Gaps API
  slug: open-benzinga-erx-gaps-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights events API
  slug: open-benzinga-events-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights fda API
  slug: open-benzinga-fda-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights Fundamentals API
  slug: open-benzinga-fundamentals-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights Government Trade Reports API
  slug: open-benzinga-government-trade-reports-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights Government Trades API
  slug: open-benzinga-government-trades-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights guidance API
  slug: open-benzinga-guidance-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights Halt Resume API
  slug: open-benzinga-halt-resume-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights Insider Transaction API
  slug: open-benzinga-insider-transaction-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights ipos API
  slug: open-benzinga-ipos-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights logos API
  slug: open-benzinga-logos-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights ma API
  slug: open-benzinga-ma-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights Market Data API
  slug: open-benzinga-market-data-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights News Analytics API
  slug: open-benzinga-news-analytics-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights News API
  slug: open-benzinga-news-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights offerings API
  slug: open-benzinga-offerings-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights Option Activity API
  slug: open-benzinga-option-activity-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights participants API
  slug: open-benzinga-participants-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights Press Releases API
  slug: open-benzinga-press-releases-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights QuoteDelayed API
  slug: open-benzinga-quotedelayed-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights ratings_analysts API
  slug: open-benzinga-ratings-analysts-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights ratings API
  slug: open-benzinga-ratings-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights ratings_firms API
  slug: open-benzinga-ratings-firms-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights removed API
  slug: open-benzinga-removed-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights splits API
  slug: open-benzinga-splits-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights status API
  slug: open-benzinga-status-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights summaries API
  slug: open-benzinga-summaries-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights Ticker Trends API
  slug: open-benzinga-ticker-trends-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights transcripts API
  slug: open-benzinga-transcripts-api
- collection_type: open
  name: Analyst Reports Raw Text Analyst Insights Webhook API
  slug: open-benzinga-webhook-api
common:
- group: agent
  href: https://artifacts.apis.io/benzinga/agentic-access/benzinga-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/benzinga-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/benzinga/rules/benzinga-rules.yml
  title: ''
  type: Spectral
  url: rules/benzinga-rules.yml
- group: design
  href: https://artifacts.apis.io/benzinga/json-ld/benzinga-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/benzinga-context.jsonld
- group: design
  href: https://artifacts.apis.io/benzinga/vocabulary/benzinga-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/benzinga-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/benzinga/asyncapi/benzinga-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/benzinga-webhooks.yml
- group: other
  href: https://artifacts.apis.io/benzinga/a2a/benzinga-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/benzinga-a2a.yml
- group: other
  href: https://artifacts.apis.io/benzinga/hosts/benzinga-hosts.yml
  title: ''
  type: Hosts
  url: hosts/benzinga-hosts.yml
- group: build
  href: https://artifacts.apis.io/benzinga/integrations/benzinga-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/benzinga-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/benzinga/vendors/benzinga-vendors.yml
  title: ''
  type: Vendors
  url: vendors/benzinga-vendors.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.benzinga.com/feed
- group: other
  href: https://artifacts.apis.io/benzinga/overlays/benzinga-press-releases-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/benzinga-press-releases-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/benzinga/security/benzinga-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/benzinga-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/benzinga/security/benzinga-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/benzinga-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/benzinga/authentication/benzinga-authentication.yml
  title: ''
  type: Authentication
  url: authentication/benzinga-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.benzinga.com
- group: start
  title: ''
  type: Portal
  url: https://www.benzinga.com/apis/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.benzinga.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Benzinga
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/benzinga
- group: company
  title: ''
  type: Blog
  url: https://www.benzinga.com/news
- group: start
  title: ''
  type: SignUp
  url: https://www.benzinga.com/apis/licensing/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.benzinga.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.benzinga.com/page/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.benzinga.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.benzinga.com/changelog/overview
- group: build
  href: https://artifacts.apis.io/benzinga/packages/benzinga-packages.yml
  title: ''
  type: Packages
  url: packages/benzinga-packages.yml
- group: build
  href: https://artifacts.apis.io/benzinga/packages/benzinga-packages.yml
  title: ''
  type: SDKs
  url: packages/benzinga-packages.yml
- group: agent
  href: https://artifacts.apis.io/benzinga/well-known/benzinga-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/benzinga-well-known.yml
- group: auth
  href: https://artifacts.apis.io/benzinga/well-known/benzinga-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/benzinga-security.txt
- group: agent
  href: https://artifacts.apis.io/benzinga/mcp/benzinga-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/benzinga-mcp.yml
- group: agent
  href: https://artifacts.apis.io/benzinga/llms/benzinga-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/benzinga-llms.txt
- group: design
  href: https://artifacts.apis.io/benzinga/conformance/benzinga-conformance.yml
  title: ''
  type: Conformance
  url: conformance/benzinga-conformance.yml
- group: design
  href: https://artifacts.apis.io/benzinga/errors/benzinga-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/benzinga-problem-types.yml
- group: design
  href: https://artifacts.apis.io/benzinga/lifecycle/benzinga-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/benzinga-lifecycle.yml
- group: auth
  title: ''
  type: Security
  url: https://www.benzinga.com/.well-known/security-policy.md
- group: design
  href: https://artifacts.apis.io/benzinga/conventions/benzinga-conventions.yml
  title: ''
  type: Conventions
  url: conventions/benzinga-conventions.yml
- group: design
  href: https://artifacts.apis.io/benzinga/components/benzinga-components.yml
  title: ''
  type: Components
  url: components/benzinga-components.yml
- group: design
  href: https://artifacts.apis.io/benzinga/data-model/benzinga-data-model.yml
  title: ''
  type: DataModel
  url: data-model/benzinga-data-model.yml
- group: agent
  href: https://artifacts.apis.io/benzinga/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  title: ''
  type: Webhooks
  url: https://docs.benzinga.com/webhook-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.benzinga.com/introduction/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.benzinga.com/api-reference/introduction
- group: operate
  title: ''
  type: Support
  url: https://help.benzinga.com/en/
- group: commercial
  href: https://artifacts.apis.io/benzinga/terms/benzinga-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/benzinga-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/benzinga/privacy/benzinga-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/benzinga-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/benzinga/eligibility/benzinga-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/benzinga-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/benzinga/data-license/benzinga-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/benzinga-data-license.yml
created: '2026-07-21'
description: Benzinga is a Detroit-based financial media and market data company (founded 2010, acquired by Beringer Capital in 2021) that licenses its newsroom and data products through a developer-first API platform at docs.benzinga.com. Products span real-time financial news (Newsfeed, Press Releases, Why Is It Moving), quantified news sentiment, a deep corporate-events Calendar (earnings, dividends, ratings, IPOs, splits, economics, FDA, M&A, government and insider trades), delayed quotes, historical OHLCV bars, fundamentals, logos, ticker trends, and earnings-call transcripts. Delivery is REST over https://api.benzinga.com with API-key auth, plus WebSocket streams, a TCP streaming service (tcp-v1.benzinga.io:11337), and a data webhook engine. OpenAPI and AsyncAPI specs are published in the public Benzinga/benzinga-docs GitHub repo. Access is licensing-led with a developer console registration flow; no public pricing page.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/benzinga.png
json_schemas:
- name: api.AcquisitionResponse
  property_count: 1
  slug: benzinga-api-acquisition-response
- name: api.AnalystInsightsResponse
  property_count: 1
  slug: benzinga-api-analyst-insights-response
- name: api.BlockTradeResponse
  property_count: 1
  slug: benzinga-api-block-trade-response
- name: api.BullsSayBearsSayResponse
  property_count: 1
  slug: benzinga-api-bulls-say-bears-say-response
- name: api.ConferenceResponse
  property_count: 1
  slug: benzinga-api-conference-response
- name: api.DividendResponse
  property_count: 1
  slug: benzinga-api-dividend-response
- name: api.EarningResponse
  property_count: 1
  slug: benzinga-api-earning-response
- name: api.EconomicResponse
  property_count: 1
  slug: benzinga-api-economic-response
- name: api.ErrorResponse
  property_count: 1
  slug: benzinga-api-error-response
- name: api.EventsResponse
  property_count: 1
  slug: benzinga-api-events-response
- name: api.FDAResponse
  property_count: 1
  slug: benzinga-api-fdaresponse
- name: api.GovernmentTradeReportsResponse
  property_count: 1
  slug: benzinga-api-government-trade-reports-response
- name: api.GuidanceResponse
  property_count: 1
  slug: benzinga-api-guidance-response
- name: api_httpapi.Chart
  property_count: 3
  slug: benzinga-api-httpapi-chart
- name: api_httpapi.tickerTrendAPIResponse
  property_count: 2
  slug: benzinga-api-httpapi-ticker-trend-apiresponse
- name: api.IPOResponse
  property_count: 1
  slug: benzinga-api-iporesponse
- name: api.NewsItem
  property_count: 14
  slug: benzinga-api-news-item
- name: api.NewsRemovedItem
  property_count: 2
  slug: benzinga-api-news-removed-item
- name: api.OfferingResponse
  property_count: 1
  slug: benzinga-api-offering-response
- name: api.RatingResponse
  property_count: 1
  slug: benzinga-api-rating-response
- name: api.SplitResponse
  property_count: 1
  slug: benzinga-api-split-response
- name: bzhttp.Resp
  property_count: 3
  slug: benzinga-bzhttp-resp
- name: domain.Calls
  property_count: 23
  slug: benzinga-domain-calls
- name: domain.Summaries
  property_count: 10
  slug: benzinga-domain-summaries
- name: domain.UpdateCallReq
  property_count: 11
  slug: benzinga-domain-update-call-req
- name: domain.UpdateParticipantReq
  property_count: 5
  slug: benzinga-domain-update-participant-req
- name: domain.UpdateSummaryReq
  property_count: 3
  slug: benzinga-domain-update-summary-req
- name: domain.UpdateTranscriptSegmentsReq
  property_count: 4
  slug: benzinga-domain-update-transcript-segments-req
- name: domain.UpdateTranscriptSpeakerReq
  property_count: 3
  slug: benzinga-domain-update-transcript-speaker-req
- name: gitlab_benzinga_io_benzinga_bzgo_pkg_models_calendar-api.ConsensusRating
  property_count: 10
  slug: benzinga-gitlab-benzinga-io-benzinga-bzgo-pkg-models-calendar-api-consensus-rating
- name: gitlab_benzinga_io_benzinga_bzgo_pkg_models_calendar-api.ErxGaps
  property_count: 38
  slug: benzinga-gitlab-benzinga-io-benzinga-bzgo-pkg-models-calendar-api-erx-gaps
- name: gitlab_benzinga_io_benzinga_bzgo_pkg_models_calendar-api.GovernmentTradeJSON
  property_count: 1
  slug: benzinga-gitlab-benzinga-io-benzinga-bzgo-pkg-models-calendar-api-government-trade-json
- name: gitlab_benzinga_io_benzinga_bzgo_pkg_models_calendar-api.HaltResume
  property_count: 13
  slug: benzinga-gitlab-benzinga-io-benzinga-bzgo-pkg-models-calendar-api-halt-resume
- name: gitlab_benzinga_io_benzinga_bzgo_pkg_models_calendar-api.InsiderTransactionFilingDoc
  property_count: 1
  slug: benzinga-gitlab-benzinga-io-benzinga-bzgo-pkg-models-calendar-api-insider-transaction-filing-doc
- name: gitlab_benzinga_io_benzinga_bzgo_pkg_models_calendar-api.OptionActivity
  property_count: 27
  slug: benzinga-gitlab-benzinga-io-benzinga-bzgo-pkg-models-calendar-api-option-activity
- name: gitlab_benzinga_io_benzinga_bzgo_pkg_models_calendar-api.RatingsAnalyst
  property_count: 9
  slug: benzinga-gitlab-benzinga-io-benzinga-bzgo-pkg-models-calendar-api-ratings-analyst
- name: gitlab_benzinga_io_benzinga_bzgo_pkg_models_calendar-api.RatingsFirm
  property_count: 5
  slug: benzinga-gitlab-benzinga-io-benzinga-bzgo-pkg-models-calendar-api-ratings-firm
- name: gitlab_benzinga_io_benzinga_bzgo_pkg_models_calendar-api.RemovedJSON
  property_count: 1
  slug: benzinga-gitlab-benzinga-io-benzinga-bzgo-pkg-models-calendar-api-removed-json
- name: models.AnalystReportRawText
  property_count: 7
  slug: benzinga-models-analyst-report-raw-text
- name: models.Newsquantified
  property_count: 96
  slug: benzinga-models-newsquantified
- name: models.TrendingTickersListAPIResponse
  property_count: 2
  slug: benzinga-models-trending-tickers-list-apiresponse
jsonld:
- class_count: 102
  name: Benzinga Context
  property_count: 526
  slug: benzinga-context
layout: provider
modified: '2026-10-06'
name: Benzinga
nav: Providers
network: true
overview: 'Benzinga publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including Newsfeed & Why Is It Moving API, Ticker Trends API, Earnings Call Transcripts API, and 40 more. Tagged areas include Finance, Market Data, Stocks, News, and Real-Time.


  The Benzinga catalog on APIs.io includes 8 event-driven AsyncAPI specifications, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Benzinga''s developer surface includes authentication, developer portal, documentation, engineering blog, signup flow, changelog, getting-started guide, and 40 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Benzinga API Rules
  rule_count: 63
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 18
  slug: benzinga-rules
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.25
      facet: regulatory
      mean: 20.6
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 56.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.86
  coverage:
    artifact_dirs: 44
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 70.4
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 58.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 41
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/benzinga/benzinga-2026-07-22T202216.png
security:
- kind: authentication
  name: Benzinga Authentication
  slug: benzinga-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Benzinga Domain Security
  slug: benzinga-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Benzinga Vulnerability Disclosure
  slug: benzinga-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: build-an-analyst-ratings-brief-for-a-ticker
  slug: benzinga-analyst-ratings-brief
  url: https://artifacts.apis.io/benzinga/skills/benzinga-analyst-ratings-brief.md
- name: research-earnings-with-calendar-transcripts-and-summaries
  slug: benzinga-earnings-research
  url: https://artifacts.apis.io/benzinga/skills/benzinga-earnings-research.md
- name: monitor-benzinga-news-and-sentiment-for-a-watchlist
  slug: benzinga-monitor-news-sentiment
  url: https://artifacts.apis.io/benzinga/skills/benzinga-monitor-news-sentiment.md
slug: benzinga
tags:
- Finance
- Market Data
- Stocks
- News
- Real-Time
- Sentiment
- Analyst Ratings
- Earnings
- Options
- Streaming
website: https://www.benzinga.com
---
