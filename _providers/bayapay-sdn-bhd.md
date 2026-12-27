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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/bayapay-sdn-bhd/security/bayapay-sdn-bhd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bayapay-sdn-bhd-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/bayapay-sdn-bhd/mcp/bayapay-sdn-bhd-mcp.yml
  title: BayaPay Wix Site MCP
  type: MCPServer
  url: mcp/bayapay-sdn-bhd-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bayapay-sdn-bhd/llms/bayapay-sdn-bhd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bayapay-sdn-bhd-llms.txt
- group: company
  title: ''
  type: Website
  url: https://bayapay.com
- group: operate
  title: ''
  type: Support
  url: https://www.bayapay.com/frequently-asked-questions
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bayapay.com/termsofuse
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bayapay.com/privacypolicy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bayapay/
- group: commercial
  href: https://artifacts.apis.io/bayapay-sdn-bhd/terms/bayapay-sdn-bhd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bayapay-sdn-bhd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bayapay-sdn-bhd/privacy/bayapay-sdn-bhd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bayapay-sdn-bhd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bayapay-sdn-bhd/eligibility/bayapay-sdn-bhd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bayapay-sdn-bhd-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bayapay-sdn-bhd/data-license/bayapay-sdn-bhd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bayapay-sdn-bhd-data-license.yml
created: '2026-07-17'
description: BayaPay Sdn Bhd is a Malaysian fintech (incorporated 2021, registration 202101021154 / 1421454-H, based in Subang Jaya, Selangor) building programmable, permission-based business and vehicle expense management on an open-loop prepaid Mastercard. Its flagship BayaFuel FuelFleet programme gives fleet operators, SMBs, corporate teams and gig workers real-time spend controls, customizable limits, fraud deterrence and digitized expense tracking across fuel, travel and operational spend. The reloadable prepaid card is issued under license from Instapay Technologies Sdn Bhd (a Bank Negara Malaysia e-money issuer and Mastercard Asia/Pacific licensee), and BayaPay is one of the first Full Functional Open-Loop payment solutions in the APAC region. A 500 Global portfolio company. The public site is Wix-powered and exposes an agent-accessible llms.txt and a hosted Wix Site MCP endpoint; no bespoke BayaPay developer/payments API is publicly documented at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bayapay-sdn-bhd.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.bayapay.com over HTTP; 7 tools listed.
  name: BayaPay Wix Site MCP
  slug: bayapay-site-mcp
modified: '2026-07-18'
name: Bayapay Sdn Bhd
nav: Providers
network: true
overview: 'Bayapay Sdn Bhd is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, Fintech, Prepaid Cards, and Expense Management.


  Bayapay Sdn Bhd''s developer surface includes support and 11 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 19.5
      score: 7.8
      weight: 0.15
    base: 12.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.98
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 11.0
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bayapay-sdn-bhd/bayapay-sdn-bhd-2026-07-25T202442.png
security:
- kind: domain-security
  name: Bayapay Sdn Bhd Domain Security
  slug: bayapay-sdn-bhd-domain-security
  summary_line: TLSv1.3 · HSTS
slug: bayapay-sdn-bhd
tags:
- Company
- Payments
- Fintech
- Prepaid Cards
- Expense Management
- Fleet Management
- Mastercard
- Malaysia
- Asia Pacific
website: https://bayapay.com
---
