---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.astrus.ai/
- group: other
  href: https://artifacts.apis.io/astrus/hosts/astrus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/astrus-hosts.yml
- group: build
  href: https://artifacts.apis.io/astrus/integrations/astrus-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/astrus-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/astrus/security/astrus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/astrus-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/astrus/security/astrus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astrus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.astrus.ai/
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@B83MOON
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.astrus.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.astrus.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/astrus-ai
- group: company
  title: ''
  type: Careers
  url: https://www.astrus.ai/careers
- group: commercial
  href: https://artifacts.apis.io/astrus/plans/astrus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/astrus-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/astrus/rate-limits/astrus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/astrus-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/astrus/terms/astrus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/astrus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/astrus/privacy/astrus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/astrus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/astrus/eligibility/astrus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/astrus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/astrus/ai-preferences/astrus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/astrus-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/astrus/data-license/astrus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/astrus-data-license.yml
coverage:
  checked: '2026-08-10'
  detail: Astrus ships its analog-layout tool only as a private authenticated web app at app.astrus.ai (an S3/CloudFront SPA behind an AWS Cognito login whose robots.txt disallows everything); the public site is a five-page Framer marketing site whose own sitemap lists only /, /careers, /404, /privacy and /terms, and which never uses the word API.
  evidence:
  - status: 200
    url: https://www.astrus.ai/sitemap.xml
  - status: 404
    url: https://www.astrus.ai/openapi.json
  - status: 404
    url: https://www.astrus.ai/.well-known/agent-card.json
  - status: 404
    url: https://www.astrus.ai/docs
  - status: 200
    url: https://app.astrus.ai/robots.txt
  - status: 302
    url: https://acg-eda-tool.auth.us-east-2.amazoncognito.com/oauth2/authorize
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Astrus is an AI-powered microchip design company automating the physical layout of analog circuits. Founded in 2022 by Brad Moon (CEO) and Zeyi Wang (CTO) and based in Toronto and Waterloo, Canada, Astrus applies deep reinforcement learning — inspired by AlphaGo-style self-play — to generate thousands of manufacturable analog chip layouts in seconds, targeting high-speed SERDES interconnects used in data-center GPUs. The platform lets circuit designers submit a schematic and receive optimized layouts in minutes rather than the weeks of manual transistor-by-transistor placement that analog EDA traditionally requires. Astrus raised $8M in seed funding led by Khosla Ventures with participation from Pradeep Sindhu, 1517 Fund, Drive Capital and Alumni Ventures. This profile was surfaced as a Khosla Ventures portfolio company; Astrus publishes no public developer API, SDK, or documentation surface at this time.
image: https://framerusercontent.com/assets/zV3g2D3ZQFZKjSTe4Mzzhce8G9A.png
layout: provider
modified: '2026-08-10'
name: Astrus
nav: Providers
network: true
overview: 'Astrus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Semiconductors, Chip Design, and Electronic Design Automation.


  Astrus'' developer surface includes engineering blog and 17 more developer resources.'
plans:
- name: Astrus Plans Pricing
  plan_count: 0
  slug: astrus-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Astrus Rate Limits
  slug: astrus-rate-limits
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    base: 14.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.42
  coverage:
    artifact_dirs: 22
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/astrus/astrus-2026-07-25T201511.png
security:
- kind: domain-security
  name: Astrus Domain Security
  slug: astrus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Astrus Trust Center
  slug: astrus-trust-center
  summary_line: SOC 2, ISO 27001
slug: astrus
tags:
- Company
- Artificial Intelligence
- Semiconductors
- Chip Design
- Electronic Design Automation
- Analog Circuits
- Machine Learning
- Reinforcement Learning
website: https://www.astrus.ai/
---
