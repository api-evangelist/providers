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
- group: company
  title: ''
  type: Blog
  url: https://www.getmurphy.ai/resources/blog
- group: company
  title: ''
  type: Website
  url: https://www.getmurphy.ai
- group: start
  title: ''
  type: Login
  url: https://web.getmurphy.ai/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getmurphy.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getmurphy.ai/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.getmurphy.ai/security-compliance
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.eu.vanta.com/getmurphy.ai/trust/0j2gt1tccqbflqfnuaubk3
- group: auth
  href: https://artifacts.apis.io/murphy/security/murphy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/murphy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/murphy/security/murphy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/murphy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/murphy/terms/murphy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/murphy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/murphy/privacy/murphy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/murphy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/murphy/compliance/murphy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/murphy-compliance.yml
- group: other
  href: https://artifacts.apis.io/murphy/eligibility/murphy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/murphy-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/murphy/data-license/murphy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/murphy-data-license.yml
created: '2026-07-17'
description: Murphy is a Barcelona-based fintech building AI voice and omnichannel agents that automate debt collection and servicing for banks, fintechs, utilities, telecoms and debt collection agencies. Founded in 2024 by Borja Sole and Marc Sanchez, the platform runs 24/7 AI agents across voice, SMS and email in 15+ languages, handling inbound and outbound recovery with human escalation, behavioural personalisation and fully audited, compliance-bounded interactions (ISO 27001, GDPR and EU AI Act aligned). Murphy claims materially higher recovery rates and 50-70% lower operational cost. It raised roughly $15M (seed + pre-seed) led by Northzone with ElevenLabs, Lakestar, Seedcamp and Enzo Ventures. Added to the API Evangelist network as a company profile; no public developer API, SDK or documentation surface is currently published.
image: https://www.getmurphy.ai/_assets/v11/88ab241b598686483a364ba6ba165444a6731235.png
layout: provider
modified: '2026-10-06'
name: Murphy
nav: Providers
network: true
overview: 'Murphy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Artificial Intelligence, Debt Collection, and Voice AI.


  Murphy''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 17.9
      score: 15.3
      weight: 0.15
    base: 16.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.83
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 15.8
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/murphy/murphy-2026-08-07T184442.png
security:
- kind: domain-security
  name: Murphy Domain Security
  slug: murphy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Murphy Trust Center
  slug: murphy-trust-center
  summary_line: ISO 27001
slug: murphy
tags:
- Company
- Fintech
- Artificial Intelligence
- Debt Collection
- Voice AI
- Financial Services
- Collection
website: https://www.getmurphy.ai
---
