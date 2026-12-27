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
    agent_skills: verified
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/bluevoyant/security/bluevoyant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluevoyant-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bluevoyant/security/bluevoyant-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bluevoyant-trust-center.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Bluevoyant
- group: company
  title: ''
  type: Website
  url: https://bluevoyant.com
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bluevoyant/tprm-mcp
created: '2026-07-17'
description: BlueVoyant is a cyber defense company that combines managed detection and response (MDR), digital risk protection, and supply-chain (third-party) cyber risk management into a cloud-native platform backed by a global security operations capability. It continuously monitors customers' internal networks, endpoints, and cloud along with their external attack surface and vendor ecosystem, using threat intelligence to detect, investigate, and remediate threats. BlueVoyant serves enterprises and governments across sectors and was added to the API Evangelist network as a portfolio lead (8vc); this profile is maintained by the enrichment pipeline against public sources.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bluevoyant.png
layout: provider
modified: '2026-07-18'
name: Bluevoyant
nav: Providers
network: true
overview: Bluevoyant is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Managed Detection and Response, Threat Intelligence, and Supply Chain Security.
random_paper: 17
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 8.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.8
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bluevoyant/bluevoyant-2026-07-25T203508.png
security:
- kind: domain-security
  name: Bluevoyant Domain Security
  slug: bluevoyant-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Bluevoyant Trust Center
  slug: bluevoyant-trust-center
  summary_line: trust center published
slug: bluevoyant
tags:
- Company
- Cybersecurity
- Managed Detection and Response
- Threat Intelligence
- Supply Chain Security
- Digital Risk Protection
- Security Operations
website: https://bluevoyant.com
---
