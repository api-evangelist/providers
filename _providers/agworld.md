---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Cloud farm-management platform for growers, agronomists, and ag retailers. Covers the Agworld Basics core, Planning, Scheduling, Precision (spray records), Insights (financial and agronomic), and Comp
  name: Agworld Farm Management Platform
  slug: platform
- description: Label, manufacturer, ingredient, and pest database powering product selection and compliance inside Agworld. Distributed publicly as the Greenbook product-label search database.
  name: Agworld DBX (Greenbook)
  slug: dbx
- description: Direct integrations with farm-equipment, weather, finance, BI, and compliance systems - including John Deere, Davis Weather Station, PIPA, Mobble, Shed, FSA Field Data, Figured, PowerBI, CalAg, Frames
  name: Agworld Integrations
  slug: integrations
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/agworld/changelog/agworld-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agworld-changelog.yml
- group: design
  href: https://artifacts.apis.io/agworld/conformance/agworld-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agworld-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agworld/llms/agworld-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agworld-llms.txt
- group: auth
  href: https://artifacts.apis.io/agworld/well-known/agworld-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agworld-help-security.txt
- group: agent
  href: https://artifacts.apis.io/agworld/well-known/agworld-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agworld-well-known.yml
- group: other
  href: https://artifacts.apis.io/agworld/hosts/agworld-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agworld-hosts.yml
- group: build
  href: https://artifacts.apis.io/agworld/integrations/agworld-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/agworld-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/agworld/vendors/agworld-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agworld-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.agworld.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.agworld.com/pricing
- group: start
  title: ''
  type: Login
  url: https://us.agworld.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.agworld.com/resources/whats-new
- group: docs
  title: ''
  type: Documentation
  url: https://help.agworld.com/
- group: commercial
  href: https://artifacts.apis.io/agworld/plans/agworld-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agworld-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/agworld/rate-limits/agworld-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agworld-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agworld/finops/agworld-finops.yml
  title: ''
  type: FinOps
  url: finops/agworld-finops.yml
- group: auth
  href: https://artifacts.apis.io/agworld/security/agworld-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agworld-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.agworld.com/us/blog/
- group: company
  title: ''
  type: Website
  url: https://www.agworld.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.agworld.com/en/
- group: operate
  title: ''
  type: Contact
  url: https://agworld.com/us/contact
- group: other
  title: ''
  type: Parent
  url: https://www.telus.com/en/agriculture
coverage:
  checked: '2026-12-02'
  detail: Neither Agworld nor its Greenbook/DBX crop-input label database documents a public API; api.greenbook.net (an observed, undocumented host) answers every GET path, including /openapi.json and /mcp discovery, with 401 "User is not valid." and the docs-to-contract generator found no endpoint on any reference page.
  evidence:
  - status: 401
    url: https://api.greenbook.net/openapi.json
  - status: 404
    url: https://www.greenbook.net/api
  - status: 200
    url: https://help.agworld.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-05-23'
description: Agworld is a collaborative farm-management platform - now part of the Semios Group and majority-owned by Telus Agriculture & Consumer Goods - used by growers, agronomists, and ag retailers to plan, schedule, record, and report on field activities. The product surface covers planning, scheduling, precision spray records, agronomic and financial insights, and compliance reporting. Agworld integrates with John Deere, Climate-style monitor data via Agworld DBX, plus Figured, PowerBI, Shed, CalAg, Frames, CART by FarmReady, and Mobble. The companion DBX product is a label, manufacturer, ingredient, and pest database (Greenbook). Agworld does not publish an open public developer portal; partner integrations are arranged through their team.
finops:
- has_sources: false
  method: generated
  name: Agworld Finops
  primary_unit: ''
  service_category: API
  slug: agworld-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/agworld.png
layout: provider
modified: '2026-05-23'
name: Agworld
nav: Providers
network: true
overview: 'Agworld is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, AgTech, Farm Management, Compliance, and Agronomy.


  Agworld''s developer surface includes changelog, pricing, documentation, engineering blog, and 18 more developer resources.'
plans:
- name: Agworld Plans Pricing
  plan_count: 1
  slug: agworld-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: Agworld Rate Limits
  slug: agworld-rate-limits
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 24.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.46
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 89.3
    operational_transparency: 28.6
  previous_composite: 24.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agworld/agworld-2026-06-20T170515.png
security:
- kind: domain-security
  name: Agworld Domain Security
  slug: agworld-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agworld
tags:
- Agriculture
- AgTech
- Farm Management
- Compliance
- Agronomy
- Telus
website: https://www.agworld.com/
---
