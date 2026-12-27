---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: HitchPin Agentic Access
  operation_count: 11
  slug: hitchpin-agentic-access
  summary_line: 11 operations · 7 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://apiv2.hitchpin.com
  baseurl_source: declared
  description: Invoices shared with a buyer.
  name: HitchPin Instant Invoice Share API
  slug: hitchpin-instant-invoice-share-api
- baseURL: https://apiv2.hitchpin.com
  baseurl_source: declared
  description: Invoices created by a seller.
  name: HitchPin Instant Invoices API
  slug: hitchpin-instant-invoices-api
- baseURL: https://apiv2.hitchpin.com
  baseurl_source: declared
  description: The rendering API from HitchPin — 3 operation(s) for rendering.
  name: HitchPin Rendering API
  slug: hitchpin-rendering-api
artifact_total: 13
collections:
- collection_type: open
  name: Django instant-invoice-share API
  slug: open-hitchpin-instant-invoice-share-api
- collection_type: open
  name: Django instant-invoice-share instant-invoices API
  slug: open-hitchpin-instant-invoices-api
- collection_type: open
  name: Django instant-invoice-share rendering API
  slug: open-hitchpin-rendering-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.hitchpin.com/news/
- group: other
  href: https://artifacts.apis.io/hitchpin/capabilities/hitchpin-capability-edges.yml
  title: HitchPin Business Capability Map
  type: CapabilityMap
  url: capabilities/hitchpin-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/hitchpin/overlays/hitchpin-django-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/hitchpin-django-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.hitchpin.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HitchPin
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/HitchPin/public-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.hitchpin.com/how-it-works
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hitchpin.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.hitchpin.com/accounts/register
- group: start
  title: ''
  type: Login
  url: https://www.hitchpin.com/accounts/login
- group: operate
  title: ''
  type: Support
  url: https://www.hitchpin.com/company/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hitchpin.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hitchpin.com/legal
- group: auth
  href: https://artifacts.apis.io/hitchpin/authentication/hitchpin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hitchpin-authentication.yml
- group: agent
  href: https://artifacts.apis.io/hitchpin/agentic-access/hitchpin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hitchpin-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hitchpin/security/hitchpin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hitchpin-domain-security.yml
- group: design
  href: https://artifacts.apis.io/hitchpin/conventions/hitchpin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hitchpin-conventions.yml
- group: design
  href: https://artifacts.apis.io/hitchpin/errors/hitchpin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hitchpin-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hitchpin/conformance/hitchpin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hitchpin-conformance.yml
- group: design
  href: https://artifacts.apis.io/hitchpin/data-model/hitchpin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hitchpin-data-model.yml
- group: agent
  href: https://artifacts.apis.io/hitchpin/mcp/hitchpin-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/hitchpin-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hitchpin/skills/hitchpin-instant-invoicing.md
  title: ''
  type: AgentSkill
  url: skills/hitchpin-instant-invoicing.md
- group: start
  href: https://artifacts.apis.io/hitchpin/sandbox/hitchpin-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hitchpin-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/hitchpin/llms/hitchpin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hitchpin-llms.txt
- group: docs
  href: https://artifacts.apis.io/hitchpin/json-schema/hitchpin-problem-details.schema.json
  title: ''
  type: JSONSchema
  url: json-schema/hitchpin-problem-details.schema.json
- group: docs
  href: https://artifacts.apis.io/hitchpin/json-schema/hitchpin-cloudevents.schema.json
  title: ''
  type: JSONSchema
  url: json-schema/hitchpin-cloudevents.schema.json
created: '2026-07-17'
description: HitchPin is an online marketplace for the agriculture and rural economy, connecting farmers, ranchers, and rural businesses to buy and sell hay and forage, grain, cattle and livestock, farm and ranch equipment, trailers, land, and custom agricultural services. Sellers operate branded storefronts, send instant invoices, and collect payment, while buyers browse and purchase listings across the United States. HitchPin publishes public OpenAPI 3.1 definitions for its marketplace and instant-invoicing service, a receipt-rendering service, and a URL-shortcode service on GitHub. The company is backed by Foundry Group.
image: https://avatars.githubusercontent.com/u/38983146?v=4
json_schemas:
- name: Hitchpin Cloudevents.Schema
  property_count: 10
  slug: hitchpin-cloudevents.schema
- name: Hitchpin Problem Details.Schema
  property_count: 7
  slug: hitchpin-problem-details.schema
layout: provider
modified: '2026-10-06'
name: HitchPin
nav: Providers
network: true
overview: 'HitchPin publishes 3 API contracts indexed on the [APIs.io](https://apis.io/) network: Instant Invoice Share API, Instant Invoices API, and Rendering API. Tagged areas include Company, Marketplace, Agriculture, Livestock, and Hay and Forage.


  The HitchPin catalog on APIs.io includes 1 Spectral governance ruleset.


  HitchPin''s developer surface includes engineering blog, documentation, getting-started guide, pricing, signup flow, support, authentication, and 19 more developer resources.'
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: HitchPin API Rules
  rule_count: 44
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 3
  slug: hitchpin-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 19.5
      score: 10.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.43
  coverage:
    artifact_dirs: 24
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 53.8
    developer_ergonomics: 32.0
    discoverability: 78.6
    operational_transparency: 4.8
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hitchpin/hitchpin-2026-07-25T221300.png
security:
- kind: authentication
  name: HitchPin Authentication
  slug: hitchpin-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: HitchPin Domain Security
  slug: hitchpin-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: Create, share, and collect on a HitchPin instant invoice
  slug: hitchpin-instant-invoicing
  url: https://artifacts.apis.io/hitchpin/skills/hitchpin-instant-invoicing.md
slug: hitchpin
tags:
- Company
- Marketplace
- Agriculture
- Livestock
- Hay and Forage
- Farm Equipment
- Invoicing
- Payments
- Rural
website: https://www.hitchpin.com
---
