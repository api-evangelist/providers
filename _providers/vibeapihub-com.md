---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Vibe API Hub Agentic Access
  operation_count: 3
  slug: vibeapihub-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://vibeapihub.com
  baseurl_source: declared
  description: The A2a API from Vibe API Hub, for a2a.
  name: Vibe API Hub A2a API
  slug: vibeapihub-com-a2a-api
- baseURL: https://vibeapihub.com
  baseurl_source: declared
  description: The Catalog.json API from Vibe API Hub, for catalog.json.
  name: Vibe API Hub Catalog.json API
  slug: vibeapihub-com-catalog-json-api
- baseURL: https://vibeapihub.com
  baseurl_source: declared
  description: The Quote API from Vibe API Hub, for quote.
  name: Vibe API Hub Quote API
  slug: vibeapihub-com-quote-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/vibeapihub-com/agentic-access/vibeapihub-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vibeapihub-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vibeapihub-com/plans/vibeapihub-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vibeapihub-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vibeapihub-com/rules/vibeapihub-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vibeapihub-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/vibeapihub-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vibeapihub-com/conventions/vibeapihub-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vibeapihub-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/vibeapihub-com/errors/vibeapihub-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vibeapihub-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vibeapihub-com/conformance/vibeapihub-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vibeapihub-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/vibeapihub-com/overlays/vibeapihub-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vibeapihub-com-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/vibeapihub-com/llms/vibeapihub-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vibeapihub-com-llms.txt
- group: other
  href: https://artifacts.apis.io/vibeapihub-com/a2a/vibeapihub-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vibeapihub-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/vibeapihub-com/hosts/vibeapihub-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vibeapihub-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/vibeapihub-com/integrations/vibeapihub-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vibeapihub-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vibeapihub-com/vendors/vibeapihub-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vibeapihub-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://vibeapihub.com/
- group: docs
  title: ''
  type: Documentation
  url: https://vibeapihub.com/agents/
- group: docs
  title: ''
  type: APIReference
  url: https://vibeapihub.com/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vibeapihub.com/terms/
- group: commercial
  title: ''
  type: Pricing
  url: https://vibeapihub.com/catalog.json
- group: auth
  href: https://artifacts.apis.io/vibeapihub-com/security/vibeapihub-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vibeapihub-com-domain-security.yml
- group: other
  title: ''
  type: AITransparency
  url: https://vibeapihub.com/teams/
created: '2026-12-24'
description: Vibe API Hub is an agent-ready storefront operated by Vibe Technologies LLC (US) that sells personally reviewed wellness services (astro feng shui forecasts, space reviews, wealth reflection plans, meditation scripts, custom listening tracks) and seats and team packs of the self-paced Human + AI Leadership course from EQ Leadership Institute. People or their software agents read a JSON catalog, request a price quote over REST or A2A JSON-RPC, and receive a Stripe Checkout link that a person confirms; nothing is charged automatically and every deliverable is reviewed by a person.
image: https://vibeapihub.com/img/x/network-globe-1600.jpg
layout: provider
modified: '2026-12-24'
name: Vibe API Hub
nav: Providers
network: true
overview: 'Vibe API Hub publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: A2a API, Catalog.json API, and Quote API. Tagged areas include Company, Agentic Commerce, A2A, Wellness, and E-Commerce.


  The Vibe API Hub catalog on APIs.io includes 1 Spectral governance ruleset.


  Vibe API Hub''s developer surface includes documentation, API reference, pricing, and 17 more developer resources.'
plans:
- name: Vibe API Hub Plans Pricing
  plan_count: 12
  slug: vibeapihub-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: Vibe API Hub Rate Limits
  slug: vibeapihub-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Vibe API Hub API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: vibeapihub-com-rules
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.64
      facet: regulatory
      mean: 19.5
      score: 8.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.18
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 47.6
    developer_ergonomics: 18.0
    discoverability: 73.2
    operational_transparency: 0.0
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
    score: 8.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Vibe API Hub Domain Security
  slug: vibeapihub-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: order-a-service
  slug: vibeapihub-com-order-a-service
  url: https://artifacts.apis.io/vibeapihub-com/skills/vibeapihub-com-order-a-service.md
slug: vibeapihub-com
tags:
- Company
- Agentic Commerce
- A2A
- Wellness
- E-Commerce
- Checkout
- Leadership Training
website: https://vibeapihub.com/
---
