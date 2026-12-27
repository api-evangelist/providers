---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Medigami health technology services, providing imaging data and analytics integration.
  name: Medigami API
  slug: medigami-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/medigami-com/mcp/medigami-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/medigami-com-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/medigami-com/plans/medigami-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/medigami-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/medigami-com/security/medigami-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/medigami-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/medigami-com/llms/medigami-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medigami-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/medigami-com/well-known/medigami-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/medigami-com-security.txt
- group: auth
  href: https://artifacts.apis.io/medigami-com/well-known/medigami-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/medigami-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/medigami-com/well-known/medigami-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/medigami-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/medigami-com/hosts/medigami-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/medigami-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/medigami-com/vendors/medigami-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/medigami-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://medigami.com/guides/glp1-costs
- group: auth
  href: https://artifacts.apis.io/medigami-com/security/medigami-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/medigami-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/medigami-com/security/medigami-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medigami-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://medigami.com/
coverage:
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://medigami.com/guides/glp1-costs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-30'
description: Medigami is a health technology company focused on providing innovative medical imaging solutions and data analytics platforms for healthcare providers. The company offers a suite of APIs that enable integration of imaging data, patient records, and analytics dashboards, facilitating streamlined workflows and improved diagnostic accuracy. Medigami’s services aim to enhance interoperability across radiology systems, support AI-driven image analysis, and deliver secure, compliant data exchange for hospitals and clinics.
image: https://medigami.com/icon-192.png
layout: provider
modified: '2026-10-30'
name: medigami-com
nav: Providers
network: true
overview: 'medigami-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health Tech, Imaging, Data Analytics, and Healthcare.


  medigami-com''s developer surface includes documentation and 12 more developer resources.'
plans:
- name: medigami-com Plans Pricing
  plan_count: 4
  slug: medigami-com-plans-pricing
random_paper: 33
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 12.1
      score: 10.7
      weight: 0.15
    base: 15.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.82
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 68.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/medigami-com/medigami-com-2026-11-03T135424.png
security:
- kind: domain-security
  name: medigami-com Domain Security
  slug: medigami-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: medigami-com Vulnerability Disclosure
  slug: medigami-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: medigami-com
tags:
- Health Tech
- Imaging
- Data Analytics
- Healthcare
website: https://medigami.com/
---
