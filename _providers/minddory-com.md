---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
  score: 24.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MindDory provides language learning features accessible via its web and app platforms. Documentation is available on the pricing page.
  name: MindDory API
  slug: minddory-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/minddory-com/mcp/minddory-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/minddory-com-mcp.yml
- group: build
  href: https://artifacts.apis.io/minddory-com/integrations/minddory-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/minddory-com-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/minddory-com/plans/minddory-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/minddory-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/minddory-com/llms/minddory-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/minddory-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/minddory-com/well-known/minddory-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/minddory-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/minddory-com/hosts/minddory-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/minddory-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/minddory-com/vendors/minddory-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/minddory-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://minddory.com/terms
- group: operate
  title: ''
  type: Support
  url: https://minddory.com/support
- group: start
  title: ''
  type: SignUp
  url: https://app.minddory.com/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://minddory.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://minddory.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://minddory.com/blog
- group: auth
  href: https://artifacts.apis.io/minddory-com/security/minddory-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/minddory-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://minddory.com/
- group: agent
  title: ''
  type: WellKnown
  url: https://api.minddory.com/.well-known/oauth-protected-resource
- group: agent
  title: ''
  type: WellKnown
  url: https://api.minddory.com/.well-known/oauth-authorization-server
- group: agent
  title: ''
  type: WellKnown
  url: https://minddory.com/.well-known/ai-catalog.json
coverage:
  checked: '2026-12-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 200
    url: https://minddory.com/connect
  - status: 405
    url: https://api.minddory.com/v1/brain/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MindDory is a smart flashcard and vocabulary‑building app that integrates with your keyboard, Chrome, and mobile devices. It uses spaced‑repetition, AI‑assisted translation, and customizable word cards to help learners of all levels retain new vocabulary. The platform offers features like word‑maps, grammar keyboards, story mode, and video‑based learning, targeting language learners, students, and professionals seeking to improve language proficiency.
image: https://minddory.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.minddory.com requiring OAuth.
  name: MindDory MCP Server
  slug: minddory-com-mcp-yml
modified: '2026-11-18'
name: MindDory
nav: Providers
network: true
overview: 'MindDory is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Language Learning, Mobile App, Vocabulary, and Artificial Intelligence.


  MindDory''s developer surface includes support, signup flow, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: MindDory Plans Pricing
  plan_count: 2
  slug: minddory-com-plans-pricing
random_paper: 34
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 18.4
      score: 13.1
      weight: 0.15
    base: 17.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.8
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.2
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 76.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MindDory Domain Security
  slug: minddory-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: minddory-com
tags:
- Education
- Language Learning
- Mobile App
- Vocabulary
- Artificial Intelligence
- Flashcards
website: https://minddory.com/
---
