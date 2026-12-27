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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/maggiegeller-com/llms/maggiegeller-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maggiegeller-com-llms.txt
- group: other
  href: https://artifacts.apis.io/maggiegeller-com/a2a/maggiegeller-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/maggiegeller-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/maggiegeller-com/well-known/maggiegeller-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maggiegeller-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/maggiegeller-com/hosts/maggiegeller-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maggiegeller-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/maggiegeller-com/vendors/maggiegeller-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maggiegeller-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/maggiegeller-com/security/maggiegeller-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maggiegeller-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maggiegeller.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://maggiegeller.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-17'
  detail: The provider's API host api.maggiegeller.com did not serve any OpenAPI/Swagger, AsyncAPI, GraphQL, gRPC, or WSDL document at standard endpoints.
  evidence:
  - status: 0
    url: https://api.maggiegeller.com/openapi.json
  - status: 0
    url: https://api.maggiegeller.com/openapi.yaml
  - status: 0
    url: https://api.maggiegeller.com/swagger.json
  - status: 0
    url: https://api.maggiegeller.com/v1/openapi.json
  - status: 0
    url: https://api.maggiegeller.com/api-docs
  - status: 0
    url: https://api.maggiegeller.com/docs
  - status: 0
    url: https://api.maggiegeller.com/redoc
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Dr. Maggie Geller, OD is a licensed optometrist providing comprehensive eye care services across Vancouver, Canada. The practice specializes in myopia management, dry eye therapy, advanced retinal imaging, and specialty contact lens fittings. With a focus on patient education, Dr. Geller offers comprehensive eye exams, vision correction solutions, and community outreach programs, serving a diverse patient base in both West Vancouver and Kitsilano.
image: https://www.maggiegeller.com/og-image.jpg
layout: provider
modified: '2026-11-17'
name: Dr. Maggie Geller, OD
nav: Providers
network: true
overview: Dr. Maggie Geller, OD is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Optometry, Healthcare, Vision Care, Myopia Management, and Dry Eye Therapy.
random_paper: 17
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 12.1
      score: 8.1
      weight: 0.15
    base: 7.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.27
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maggiegeller-com/maggiegeller-com-2026-12-08T225731.png
security:
- kind: domain-security
  name: Dr. Maggie Geller, OD Domain Security
  slug: maggiegeller-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: maggiegeller-com
tags:
- Optometry
- Healthcare
- Vision Care
- Myopia Management
- Dry Eye Therapy
website: https://maggiegeller.com/
---
