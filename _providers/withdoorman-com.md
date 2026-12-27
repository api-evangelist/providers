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
    auth_clarity: bearer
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
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Doorman provides an API for form spam protection, described in the developer portal.
  name: Doorman API
  slug: doorman-api
- baseURL: https://withdoorman.com
  baseurl_source: declared
  description: Doorman API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Doorman API
  slug: withdoorman-com-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/withdoorman-com/capabilities/withdoorman-com-capability-edges.yml
  title: Doorman Business Capability Map
  type: CapabilityMap
  url: capabilities/withdoorman-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/withdoorman-com/plans/withdoorman-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/withdoorman-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/withdoorman-com/rules/withdoorman-com-rules.yml
  title: ''
  type: Spectral
  url: rules/withdoorman-com-rules.yml
- group: design
  href: https://artifacts.apis.io/withdoorman-com/json-ld/withdoorman-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/withdoorman-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/withdoorman-com/vocabulary/withdoorman-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/withdoorman-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/withdoorman-com/data-model/withdoorman-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/withdoorman-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/withdoorman-com/conformance/withdoorman-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/withdoorman-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/withdoorman-com/llms/withdoorman-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/withdoorman-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/withdoorman-com/mcp/withdoorman-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/withdoorman-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/withdoorman-com/hosts/withdoorman-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/withdoorman-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://withdoorman.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://withdoorman.com/for/developers
- group: auth
  href: https://artifacts.apis.io/withdoorman-com/security/withdoorman-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/withdoorman-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withdoorman.com/
- group: docs
  title: ''
  type: Documentation
  url: https://withdoorman.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://withdoorman.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://withdoorman.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://withdoorman.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://withdoorman.com/support
- group: operate
  title: ''
  type: Status
  url: https://withdoorman.com/status
- group: agent
  title: ''
  type: llms.txt
  url: https://withdoorman.com/llms.txt
created: '2026-11-28'
description: Doorman provides AI‑powered form spam protection that reads every message submitted through web forms, filtering out bots, phishing, and unwanted sales pitches. It integrates with platforms like Webflow, Framer, Squarespace, Next.js, WordPress, HubSpot and custom code via a single API endpoint, offering real‑time decision making, webhook notifications, and MCP‑ready tooling for developers and agencies.
image: https://withdoorman.com/og.png
json_schemas:
- name: PostApiContactRequest
  property_count: 3
  slug: withdoorman-com-post-api-contact-request
- name: PostApiContactResponse
  property_count: 1
  slug: withdoorman-com-post-api-contact-response
- name: PostV1CheckRequest
  property_count: 3
  slug: withdoorman-com-post-v1-check-request
jsonld:
- class_count: 3
  name: Withdoorman Com Context
  property_count: 4
  slug: withdoorman-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at withdoorman.com.
  name: Doorman MCP Server
  slug: withdoorman-com-mcp-yml
modified: '2026-11-28'
name: Doorman
nav: Providers
network: true
overview: 'Doorman is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Spam Protection, Form Automation, Artificial Intelligence, Software-as-a-Service, and Developer Tools.


  The Doorman catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Doorman''s developer surface includes documentation, pricing, support, status page, and 17 more developer resources.'
plans:
- name: Doorman Plans Pricing
  plan_count: 3
  slug: withdoorman-com-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Doorman API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: withdoorman-com-rules
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 32.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.17
  coverage:
    artifact_dirs: 18
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 23.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Doorman Domain Security
  slug: withdoorman-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: withdoorman-com
tags:
- Spam Protection
- Form Automation
- Artificial Intelligence
- Software-as-a-Service
- Developer Tools
website: https://withdoorman.com/
---
