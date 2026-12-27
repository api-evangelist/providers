---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.latolabs.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.latolabs.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.latolabs.io/terms
- group: operate
  title: ''
  type: Support
  url: https://www.latolabs.io/contact
- group: start
  title: ''
  type: Demo
  url: https://www.latolabs.io/book
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/latoio
- group: other
  title: Y Combinator company profile
  type: CompanyProfile
  url: https://www.ycombinator.com/companies/lato
- group: auth
  href: https://artifacts.apis.io/lato/well-known/lato-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lato-security.txt
- group: agent
  href: https://artifacts.apis.io/lato/well-known/lato-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lato-well-known.yml
- group: auth
  href: https://artifacts.apis.io/lato/security/lato-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lato-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.latolabs.io/security
- group: auth
  href: https://artifacts.apis.io/lato/security/lato-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lato-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lato/llms/lato-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lato-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lato/terms/lato-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lato-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lato/privacy/lato-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lato-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lato/eligibility/lato-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lato-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lato/ai-preferences/lato-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lato-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lato/data-license/lato-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lato-data-license.yml
created: '2026-07-17'
description: Lato (LATO Labs) is a San Francisco company building an agent-native research and simulation platform for investors. Its agents source and conduct hundreds of voice interviews with verified domain experts and customers in any language, each returned with a recording, transcript and thematic analysis, then combine those interviews with thousands of documents from public sources and a fund's own proprietary knowledge into a single commercial study. The study becomes a live simulation of the market that analysts can question and run scenarios against to predict where a market is headed. Investors use Lato for commercial due diligence, expert interviews, market sizing, competitive mapping, customer interviews, pricing studies, deal sourcing, inbound screening and portfolio value creation, compressing research that traditionally costs hundreds of thousands of dollars and takes weeks into hours. The product integrates with the tools investment teams already run on, including Outlook,
  SharePoint, Gmail, Google Drive, Slack, Teams, Excel, Affinity, Attio, Harmonic and Granola. Lato was founded by Tymek Staniszewski (CEO) and Tien Chu (CTO), is backed by Y Combinator (Summer 2026), and builds on Anthropic, OpenAI and ElevenLabs. As of this profile Lato publishes no public developer API, documentation or SDKs; the company surface is captured here for discovery and the repository will be re-enriched when a developer program appears.
image: https://latolabs.io/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.latolabs.io over HTTP.
  name: Lato MCP Server
  slug: lato
modified: '2026-07-19'
name: Lato
nav: Providers
network: true
overview: 'Lato is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Agents, Market Research, and Due Diligence.


  Lato''s developer surface includes support and 17 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 14.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.02
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 9.5
  previous_composite: 15.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lato/lato-2026-10-11T191528.png
security:
- kind: domain-security
  name: Lato Domain Security
  slug: lato-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lato Vulnerability Disclosure
  slug: lato-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: lato
tags:
- Company
- Artificial Intelligence
- Agents
- Market Research
- Due Diligence
- Investment
- Venture Capital
- Private Equity
- Simulation
- Voice
website: https://www.latolabs.io/
---
