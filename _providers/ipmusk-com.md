---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: IPMusk Agentic Access
  operation_count: 22
  slug: ipmusk-com-agentic-access
  summary_line: 22 operations · 9 acting
api_count: 1
apis:
- baseURL: https://ipmusk.com
  baseurl_source: declared
  description: The Locations API from IPMusk — 1 operation(s) for locations.
  name: IPMusk Locations API
  slug: ipmusk-com-locations-api
- baseURL: https://ipmusk.com
  baseurl_source: declared
  description: The Me API from IPMusk — 1 operation(s) for me.
  name: IPMusk Me API
  slug: ipmusk-com-me-api
- baseURL: https://ipmusk.com
  baseurl_source: declared
  description: The Openapi.json API from IPMusk — 1 operation(s) for openapi.json.
  name: IPMusk Openapi.json API
  slug: ipmusk-com-openapi-json-api
- baseURL: https://ipmusk.com
  baseurl_source: declared
  description: The Orders API from IPMusk — 3 operation(s) for orders.
  name: IPMusk Orders API
  slug: ipmusk-com-orders-api
- baseURL: https://ipmusk.com
  baseurl_source: declared
  description: The Plans API from IPMusk — 1 operation(s) for plans.
  name: IPMusk Plans API
  slug: ipmusk-com-plans-api
- baseURL: https://ipmusk.com
  baseurl_source: declared
  description: The Products API from IPMusk — 1 operation(s) for products.
  name: IPMusk Products API
  slug: ipmusk-com-products-api
- baseURL: https://ipmusk.com
  baseurl_source: declared
  description: The Quotes API from IPMusk — 1 operation(s) for quotes.
  name: IPMusk Quotes API
  slug: ipmusk-com-quotes-api
- baseURL: https://ipmusk.com
  baseurl_source: declared
  description: The Residential API from IPMusk — 3 operation(s) for residential.
  name: IPMusk Residential API
  slug: ipmusk-com-residential-api
- baseURL: https://ipmusk.com
  baseurl_source: declared
  description: The Static Proxies API from IPMusk — 5 operation(s) for static proxies.
  name: IPMusk Static Proxies API
  slug: ipmusk-com-static-proxies-api
- baseURL: https://ipmusk.com
  baseurl_source: declared
  description: The Tickets API from IPMusk — 3 operation(s) for tickets.
  name: IPMusk Tickets API
  slug: ipmusk-com-tickets-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/ipmusk-com/capabilities/ipmusk-com-capability-edges.yml
  title: IPMusk Business Capability Map
  type: CapabilityMap
  url: capabilities/ipmusk-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ipmusk-com/agentic-access/ipmusk-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ipmusk-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ipmusk-com/plans/ipmusk-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ipmusk-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ipmusk-com/rules/ipmusk-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ipmusk-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ipmusk-com/json-ld/ipmusk-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ipmusk-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ipmusk-com/vocabulary/ipmusk-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ipmusk-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ipmusk-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ipmusk-com/data-model/ipmusk-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ipmusk-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/ipmusk-com/conventions/ipmusk-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ipmusk-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/ipmusk-com/conventions/ipmusk-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ipmusk-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ipmusk-com/authentication/ipmusk-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ipmusk-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/ipmusk-com/errors/ipmusk-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ipmusk-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ipmusk-com/conformance/ipmusk-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ipmusk-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ipmusk-com/llms/ipmusk-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ipmusk-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/ipmusk-com/well-known/ipmusk-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ipmusk-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ipmusk-com/hosts/ipmusk-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ipmusk-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ipmusk-com/vendors/ipmusk-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ipmusk-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ipmusk.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://ipmusk.com/support
- group: start
  title: ''
  type: SignUp
  url: https://ipmusk.com/register?returnTo=%2F&locale=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ipmusk.com/legal/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://ipmusk.com/docs/isp
- group: company
  title: ''
  type: Blog
  url: https://ipmusk.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://ipmusk.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://ipmusk.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/ipmusk-com/security/ipmusk-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ipmusk-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ipmusk.com/
created: '2026-11-12'
description: IPMusk provides residential, static ISP, and datacenter proxy services, offering rotating IP addresses for web scraping, social media automation, and e‑commerce monitoring. The platform includes a dashboard, API access, and tools for authentication, pricing, and support. It targets developers and businesses needing reliable, low‑cost proxy solutions worldwide, with features such as IP quality checks, anti‑detect browser integration, and 24‑hour refunds for unused traffic.
image: https://ipmusk.com/images/ipmusk-hero-relay-haze-v2.cleaned.webp
jsonld:
- class_count: 1
  name: Ipmusk Com Context
  property_count: 2
  slug: ipmusk-com-context
layout: provider
modified: '2026-11-12'
name: IPMusk
nav: Providers
network: true
overview: 'IPMusk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Locations API, Me API, Openapi.json API, and 7 more. Tagged areas include Proxy, Web Scraping, Data Collection, and Developer Tools.


  The IPMusk catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IPMusk''s developer surface includes authentication, support, signup flow, documentation, engineering blog, getting-started guide, API reference, and 20 more developer resources.'
plans:
- name: IPMusk Plans Pricing
  plan_count: 7
  slug: ipmusk-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: IPMusk API Rules
  rule_count: 49
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 4
  slug: ipmusk-com-rules
score:
  band: developing
  composite: 43.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.55
  coverage:
    artifact_dirs: 26
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 55.4
    developer_ergonomics: 48.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 43.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ipmusk-com/ipmusk-com-2026-12-08T221220.png
security:
- kind: authentication
  name: IPMusk Authentication
  slug: ipmusk-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: IPMusk Domain Security
  slug: ipmusk-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: ipmusk-com-order-static-proxy
  slug: ipmusk-com-order-static-proxy
  url: https://artifacts.apis.io/ipmusk-com/skills/ipmusk-com-order-static-proxy.md
slug: ipmusk-com
tags:
- Proxy
- Web Scraping
- Data Collection
- Developer Tools
website: https://ipmusk.com/
---
