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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/eunice/security/eunice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eunice-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/eunice/llms/eunice-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eunice-llms.txt
- group: company
  title: ''
  type: Website
  url: https://eunice.ai/
- group: company
  title: ''
  type: Blog
  url: https://eunice.ai/blog
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.eu.vanta.com/eunice.ai/trust/siy0j28scq653o6k5baea
- group: auth
  href: https://artifacts.apis.io/eunice/security/eunice-trust-center.yml
  title: ''
  type: Compliance
  url: security/eunice-trust-center.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eunice.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eunice.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:support@eunice.ai
- group: company
  title: ''
  type: Careers
  url: https://eunice.ai/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/euniceai/
- group: other
  title: ''
  type: X
  url: https://x.com/eunice_ai1
- group: commercial
  href: https://artifacts.apis.io/eunice/terms/eunice-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/eunice-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/eunice/privacy/eunice-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/eunice-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/eunice/compliance/eunice-compliance.yml
  title: ''
  type: Attestations
  url: compliance/eunice-compliance.yml
- group: docs
  href: https://artifacts.apis.io/eunice/ai-preferences/eunice-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/eunice-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/eunice/data-license/eunice-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/eunice-data-license.yml
created: '2026-07-17'
description: Eunice is a London-based AI fintech building institutional-grade due diligence and monitoring infrastructure for digital assets and private markets. Its platform automates token due diligence, classification, risk analysis, and disclosure requirements — including an AI-powered MiCA whitepaper library for streamlining compliance with the EU's Markets in Crypto-Assets Regulation — and delivers insights through a dashboard and API to exchanges, funds, custodians, issuers, and regulators. Founded in 2021 by Yi Luo, a second-time fintech entrepreneur and former VC, Eunice raised $8M in combined Seed and Pre-Seed funding led by Moonfire Ventures and Speedinvest with participation from Openspace Ventures in 2026, and counts Coinbase, Crypto.com, Copper, and Zodia Custody among its clients.
image: https://framerusercontent.com/assets/Ep1Xh8MWpsASZ3okbXOWDZjNc.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.eunice.ai over HTTP.
  name: Eunice MCP Server
  slug: eunice
modified: '2026-07-19'
name: Eunice
nav: Providers
network: true
overview: 'Eunice is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compliance, Due Diligence, Digital Assets, and Cryptocurrency.


  Eunice''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 15.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.55
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 14.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eunice/eunice-2026-07-25T213659.png
security:
- kind: domain-security
  name: Eunice Domain Security
  slug: eunice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Eunice Trust Center
  slug: eunice-trust-center
  summary_line: SOC 2 Type II, GDPR
slug: eunice
tags:
- Company
- Compliance
- Due Diligence
- Digital Assets
- Cryptocurrency
- RegTech
- Fintech
- Artificial Intelligence
- Risk Monitoring
- MiCA
website: https://eunice.ai/
---
