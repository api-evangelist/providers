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
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.understoodcare.com/
- group: auth
  href: https://artifacts.apis.io/understood-care/security/understood-care-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/understood-care-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://understoodcare.com/security
- group: agent
  href: https://artifacts.apis.io/understood-care/llms/understood-care-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/understood-care-llms.txt
- group: auth
  href: https://artifacts.apis.io/understood-care/well-known/understood-care-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/understood-care-security.txt
- group: agent
  href: https://artifacts.apis.io/understood-care/well-known/understood-care-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/understood-care-well-known.yml
- group: other
  href: https://artifacts.apis.io/understood-care/hosts/understood-care-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/understood-care-hosts.yml
- group: other
  href: https://artifacts.apis.io/understood-care/vendors/understood-care-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/understood-care-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.understoodcare.com/
- group: auth
  href: https://artifacts.apis.io/understood-care/security/understood-care-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/understood-care-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/understood-care/security/understood-care-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/understood-care-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://understoodcare.com
- group: commercial
  title: ''
  type: Pricing
  url: https://understoodcare.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://understoodcare.com/hipaa-notice/#Privacy-Policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://understoodcare.com/hipaa-notice/#Terms-of-Use
- group: company
  title: ''
  type: Blog
  url: https://understoodcare.com/articles/
- group: company
  title: ''
  type: BlogRSS
  url: https://understoodcare.com/feed.xml
- group: operate
  title: ''
  type: Support
  url: https://understoodcare.com/faq/
- group: start
  title: ''
  type: Login
  url: https://app.understoodcare.com/
- group: company
  title: ''
  type: Careers
  url: https://job-boards.greenhouse.io/understoodcare
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/understood-care/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@UnderstoodCare
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://understoodcare.com/hipaa-notice/
coverage:
  checked: '2026-12-24'
  detail: Understood Care is a consumer Medicare patient-advocacy service whose site, llms.txt and empty GitHub org document no API or developer program; the only backend seen is its own app GraphQL at api.understoodcare.com, which answers 401 to anonymous calls and is not offered to outsiders.
  evidence:
  - status: 200
    url: https://understoodcare.com/
  - status: 200
    url: https://understoodcare.com/llms.txt
  - status: 200
    url: https://api.github.com/orgs/UnderstoodCare/repos
  - status: 401
    url: https://api.understoodcare.com/v1/graphql
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Understood Care (formerly Kible Health; Y Combinator-backed) is a virtual patient-advocacy service for Medicare beneficiaries and their families. A dedicated advocate, supported by a clinical team of board-certified physicians and nurse practitioners, helps with appointments, claims, appeals, bills and care coordination across the United States, billed to Medicare as Community Health Integration and Principal Illness Navigation services. Its trust center describes AI-powered voice agents and workflow tools behind the service. It publishes no public API, developer portal or machine-readable contract; the only observed backend surface is a credential-gated GraphQL endpoint used by its own patient app.
image: https://understoodcare.com/webflow-assets/a1a2ad30-6887c54c3013ea38603b90b0_share-image.png
layout: provider
modified: '2026-12-24'
name: Understood Care
nav: Providers
network: true
overview: 'Understood Care is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medicare, Patient Advocacy, and Care Navigation.


  Understood Care''s developer surface includes pricing, engineering blog, support, YouTube channel, and 19 more developer resources.'
plans:
- name: Understood Care Plans Pricing
  plan_count: 0
  slug: understood-care-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 12.1
      score: 23.4
      weight: 0.15
    base: 19.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.72
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Understood Care Domain Security
  slug: understood-care-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Understood Care Vulnerability Disclosure
  slug: understood-care-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Understood Care Trust Center
  slug: understood-care-trust-center
  summary_line: HIPAA
slug: understood-care
tags:
- Company
- Healthcare
- Medicare
- Patient Advocacy
- Care Navigation
- Telehealth
- HIPAA
website: https://understoodcare.com
---
