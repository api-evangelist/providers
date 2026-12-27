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
  href: https://artifacts.apis.io/quaise-energy/security/quaise-energy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/quaise-energy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/quaise-energy/security/quaise-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quaise-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.quaise.com/
- group: company
  title: ''
  type: Blog
  url: https://www.quaise.com/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quaise.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quaise.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/quaise-energy/well-known/quaise-energy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quaise-energy-well-known.yml
- group: auth
  href: https://artifacts.apis.io/quaise-energy/well-known/quaise-energy-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/quaise-energy-security.txt
- group: agent
  href: https://artifacts.apis.io/quaise-energy/llms/quaise-energy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quaise-energy-llms.txt
- group: commercial
  href: https://artifacts.apis.io/quaise-energy/terms/quaise-energy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/quaise-energy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/quaise-energy/privacy/quaise-energy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/quaise-energy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/quaise-energy/eligibility/quaise-energy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/quaise-energy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/quaise-energy/ai-preferences/quaise-energy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/quaise-energy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/quaise-energy/data-license/quaise-energy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/quaise-energy-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: 'Quaise Energy sells millimeter-wave drilling hardware and geothermal power, not software: contract discovery found no OpenAPI/GraphQL/MCP/A2A surface on any host, and the only web application (an LCOE calculator) is a client-side React app behind an AWS Cognito login whose shipped bundle still carries a DEV config pointing at a backend host that 404s at every path.'
  evidence:
  - status: 404
    url: https://www.quaise.com/openapi.json
  - status: 404
    url: https://www.quaise.com/.well-known/api-catalog
  - status: 404
    url: https://www.quaise.com/.well-known/agent-card.json
  - status: 404
    url: https://www.quaise.com/developers
  - status: 200
    url: https://www.quaise.com/.well-known/security.txt
  - status: 404
    url: https://quaise-play-research.com/openapi.json
  reason: not-a-software-company
  state: none
created: '2026-08-26'
description: 'Quaise Energy is a deep-geothermal energy company and MIT spinout, founded in 2018 by Carlos Araque and Matthew Houde out of a decade of millimeter-wave research by Paul Woskov at the MIT Plasma Science and Fusion Center. Quaise is developing millimeter-wave (MMW) drilling — using a gyrotron to vaporize rather than grind rock — to reach supercritical conditions several kilometers down, where temperatures approach 500 degrees C, and to convert existing fossil-fuel power stations to superhot geothermal baseload. The company drilled 100 meters with the technique at its Central Texas field site in 2025. Quaise is an energy and hardware company: it publishes no developer program, no public API, and no machine-readable API contract. Its only public web application is a levelized-cost-of-energy (LCOE) calculator whose full functionality sits behind an AWS Cognito login.'
image: https://d19xrwp2bu8dt3.cloudfront.net/general/Quaise-link-img1.png
layout: provider
modified: '2026-08-26'
name: Quaise Energy
nav: Providers
network: true
overview: 'Quaise Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Geothermal, Clean Energy, and Drilling.


  Quaise Energy''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 13.2
      score: 18.4
      weight: 0.15
    base: 14.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.46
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
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 15.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/quaise-energy/quaise-energy-2026-09-02T152553.png
security:
- kind: domain-security
  name: Quaise Energy Domain Security
  slug: quaise-energy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Quaise Energy Vulnerability Disclosure
  slug: quaise-energy-vulnerability-disclosure
  summary_line: no policy recorded
slug: quaise-energy
tags:
- Company
- Energy
- Geothermal
- Clean Energy
- Drilling
- Deep Tech
- Climate Tech
- Hardware
website: https://www.quaise.com/
---
