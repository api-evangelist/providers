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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/cambouch-com/plans/cambouch-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cambouch-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/cambouch-com/well-known/cambouch-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cambouch-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cambouch-com/hosts/cambouch-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cambouch-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cambouch-com/vendors/cambouch-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cambouch-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cambouch.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://cambouch.com/pricing
- group: auth
  href: https://artifacts.apis.io/cambouch-com/security/cambouch-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cambouch-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cambouch.com/
- group: other
  href: https://artifacts.apis.io/cambouch-com/privacy/cambouch-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cambouch-com-privacy-policy.yml
coverage:
  checked: '2026-11-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found on api.cambouch.com
  evidence:
  - status: 0
    url: https://api.cambouch.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-04'
description: StudioMotion provides animated graphic films, interactive 3D objects, optical visuals and interface effects through an MCP library for AI tools like Claude, Cursor, Lovable and ChatGPT. It offers a catalog of themes and motion‑graphics assets, pricing plans, and a sign‑in portal for creators. The platform showcases premium motion‑graphics, 3D showcases, and customizable visual effects for web and app experiences, targeting developers and designers seeking high‑quality motion assets.
image: https://pub-bb2e103a32db4e198524a2e9ed8f35b4.r2.dev/lovp_3qgz8g1tsz821bprgnb28yw9vw/1cd2489fead3101c85702344dac90295_1793035689947.png
layout: provider
modified: '2026-11-04'
name: StudioMotion
nav: Providers
network: true
overview: 'StudioMotion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  StudioMotion''s developer surface includes pricing and 8 more developer resources.'
plans:
- name: StudioMotion Plans Pricing
  plan_count: 2
  slug: cambouch-com-plans-pricing
random_paper: 38
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 15.1
      score: 8.1
      weight: 0.15
    base: 11.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.54
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 10.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cambouch-com/cambouch-com-2026-12-08T195247.png
security:
- kind: domain-security
  name: StudioMotion Domain Security
  slug: cambouch-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cambouch-com
tags:
- Company
website: https://cambouch.com/
---
