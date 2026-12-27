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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/netic/security/netic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.netic.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.netic.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.netic.ai/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://cybernetic-labs.secureframetrust.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/netic-ai
- group: other
  title: ''
  type: X
  url: https://x.com/Netic_AI
- group: other
  href: https://artifacts.apis.io/netic/privacy/netic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/netic-privacy-policy.yml
created: '2026-07-17'
description: Netic (legal entity Cybernetic Labs Inc.), headquartered in San Francisco, builds production-grade autonomous AI systems for America's essential service industries — home services, pest control, roofing, consumer health, and veterinary. Its AI Growth Engine spans speech, text, and data with products including Convert (autonomous multi-channel job booking into CRM/FSM systems), Cultivate (autonomous upsell and membership campaigns), Empower (analytics and data-driven decision support), and Evaluate (AI call-center scoring), with Expand announced as coming soon. Netic is backed by Founders Fund, Greylock, and SV Angel. As of this enrichment pass the company publishes no public API, developer portal, OpenAPI, or SDKs; this profile captures its identity, blog, privacy policy, domain-security posture, and its Secureframe-hosted trust center.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/netic.png
layout: provider
modified: '2026-07-20'
name: Netic
nav: Providers
network: true
overview: 'Netic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Autonomous Agents, Home Services, and Field Service Management.


  Netic''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 17.9
      score: 5.5
      weight: 0.15
    base: 7.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.98
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/netic/netic-2026-08-07T184935.png
security:
- kind: domain-security
  name: Netic Domain Security
  slug: netic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Netic Trust Center
  slug: netic-trust-center
  summary_line: trust center published
slug: netic
tags:
- Company
- Artificial Intelligence
- Autonomous Agents
- Home Services
- Field Service Management
- Voice AI
- Automation
- Software-as-a-Service
website: https://www.netic.ai/
---
