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
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.basata.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.basata.ai/insights
- group: start
  title: Request a Demo
  type: SignUp
  url: https://www.basata.ai/demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.basata.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.basata.ai/terms-conditions
- group: company
  title: ''
  type: Careers
  url: https://www.basata.ai/about-team#careers
- group: other
  title: ''
  type: Podcast
  url: https://www.basata.ai/podcast
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/basata
- group: auth
  title: HIPAA compliant; SOC 2 attestation
  type: Compliance
  url: https://www.basata.ai/privacy-policy
- group: design
  href: https://artifacts.apis.io/basata/conformance/basata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/basata-conformance.yml
- group: auth
  href: https://artifacts.apis.io/basata/security/basata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/basata-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/basata/terms/basata-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/basata-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/basata/privacy/basata-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/basata-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/basata/eligibility/basata-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/basata-eligibility.yml
created: '2026-07-17'
description: Basata is a Phoenix-based healthcare AI company building the operational layer for American medical practices. Its AI agents automate back-office administrative work — processing patient referrals, answering phone calls 24/7, and managing faxes and patient communications — while integrating with existing EHR systems so clinical staff can focus on patient care instead of paperwork. Founded in 2024 by Kaled Alhanafi (CEO, formerly Lyft and Cruise), Chetan Patel (co-founder and president, formerly Medtronic), and Vivin Paliath (co-founder and CTO), Basata raised a $21M Series A led by Basis Set Ventures with Cowboy Ventures and PHX Ventures participating (~$24.5M total). The platform is marketed as fully HIPAA-compliant and the company publishes a SOC 2 attestation. Basata does not currently expose a public developer API or documentation surface; this profile captures its public identity and web properties.
image: https://cdn.prod.website-files.com/67e26595de77ed632a136c2f/683ee6393be8213ea585d88b_9fdb9694391b29f651b119379c6eb5be_Momkai_Basata_OG_Image.jpg
layout: provider
modified: '2026-07-18'
name: Basata
nav: Providers
network: true
overview: 'Basata is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, AI Agents, and Health IT.


  Basata''s developer surface includes engineering blog, signup flow, and 12 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 16.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.87
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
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
  previous_composite: 16.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/basata/basata-2026-07-25T202411.png
security:
- kind: domain-security
  name: Basata Domain Security
  slug: basata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: basata
tags:
- Company
- Healthcare
- Artificial Intelligence
- AI Agents
- Health IT
- Medical Practice Administration
- Voice AI
- Automation
- HIPAA
website: https://www.basata.ai/
---
