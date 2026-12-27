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
    agent_skills: partial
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
  score: 3.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.givelegacy.com/
- group: agent
  href: https://artifacts.apis.io/legacy/llms/legacy-llms.txt
  title: Legacy llms.txt
  type: LLMsTxt
  url: llms/legacy-llms.txt
- group: auth
  href: https://artifacts.apis.io/legacy/security/legacy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/legacy-domain-security.yml
- group: design
  href: https://artifacts.apis.io/legacy/conformance/legacy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/legacy-conformance.yml
- group: auth
  title: CLIA 31D2285605, CLEP PFI 6002, HIPAA
  type: Compliance
  url: https://www.givelegacy.com/resources/legacy-our-views-on-privacy-and-data-collection
- group: company
  title: Resources
  type: Blog
  url: https://www.givelegacy.com/resources/
- group: operate
  title: Contact
  type: Support
  url: https://www.givelegacy.com/contact/
- group: operate
  title: FAQ
  type: HelpCenter
  url: https://www.givelegacy.com/faq/
- group: start
  title: Client portal
  type: Login
  url: https://client.givelegacy.com/
- group: commercial
  title: Sperm testing kit pricing
  type: Pricing
  url: https://www.givelegacy.com/sperm-testing-kit/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.givelegacy.com/privacy-policy/
- group: other
  title: ''
  type: RefundPolicy
  url: https://www.givelegacy.com/refund-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/givelegacy
- group: company
  title: ''
  type: About
  url: https://www.givelegacy.com/about/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/givelegacy
- group: other
  href: https://artifacts.apis.io/legacy/privacy/legacy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/legacy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/legacy/compliance/legacy-compliance.yml
  title: ''
  type: Attestations
  url: compliance/legacy-compliance.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.givelegacy.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://givelegacy.com/.well-known/agent-skills/index.json
created: '2026-07-17'
description: Legacy is a United States direct-to-consumer male fertility company offering at-home sperm testing and sperm cryopreservation without a clinic visit. Customers order a collection kit online, provide a sample at home, and return it by free overnight shipping to Legacy's CLIA-certified, CLEP-approved laboratory, where results appear in a private client dashboard within 48 hours of receipt. Services span basic, standard, and advanced semen analysis (count, concentration, motility, morphology, and Halosperm sperm DNA fragmentation), STI testing, multi-year sperm storage bundles, and male fertility supplements. Legacy serves people trying to conceive and those preserving fertility ahead of a vasectomy, testosterone therapy, gender-affirming care, cancer treatment, or military deployment, and is in-network with selected insurers and employer fertility benefit programs. Legacy publishes no public developer API; its notable machine-readable surface is a first-party llms.txt written
  for AI answer engines.
image: https://cdn.prod.website-files.com/68810031238f07e042d93aed/69208c76fcc929978549dbd5_Legacy%20sperm%20testing%20and%20freezing.jpg
layout: provider
modified: '2026-07-19'
name: Legacy
nav: Providers
network: true
overview: 'Legacy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Fertility, Male Fertility, and Diagnostics.


  Legacy''s developer surface includes engineering blog, support, pricing, and 16 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 12.1
      score: 12.2
      weight: 0.15
    base: 19.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.54
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 19.5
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
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/legacy/legacy-2026-07-25T224824.png
security:
- kind: domain-security
  name: Legacy Domain Security
  slug: legacy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: legacy
tags:
- Company
- Healthcare
- Fertility
- Male Fertility
- Diagnostics
- Laboratory
- Telehealth
- Cryopreservation
- Direct to Consumer
- Health Insurance
website: https://www.givelegacy.com/
---
