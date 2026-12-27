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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP server providing tool references for AI assistants, supporting read and write scopes, with rate limits and error handling as described on the tools page.
  name: Dinner Button MCP API
  slug: dinner-button-mcp-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/dinnerbutton-com/security/dinnerbutton-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/dinnerbutton-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/dinnerbutton-com/llms/dinnerbutton-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dinnerbutton-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/dinnerbutton-com/well-known/dinnerbutton-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dinnerbutton-com-security.txt
- group: agent
  href: https://artifacts.apis.io/dinnerbutton-com/well-known/dinnerbutton-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dinnerbutton-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/dinnerbutton-com/hosts/dinnerbutton-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dinnerbutton-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/dinnerbutton-com/vendors/dinnerbutton-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dinnerbutton-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/dinnerbutton-com/security/dinnerbutton-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dinnerbutton-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dinnerbutton-com/security/dinnerbutton-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dinnerbutton-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dinnerbutton.com
- group: docs
  title: ''
  type: Documentation
  url: https://dinnerbutton.com/agents/tools
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dinnerbutton.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dinnerbutton.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://dinnerbutton.com/help
coverage:
  checked: '2026-11-18'
  detail: The provider documents an MCP API but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract is published.
  evidence:
  - status: 200
    url: https://dinnerbutton.com/agents/tools
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Dinner Button is a meal planning, pantry tracking, and shopping list service designed for households. It offers a web app and an iPhone app (via TestFlight) that helps users decide what to cook each evening, manage pantry inventory, plan weekly meals, and generate shopping lists. The platform operates in beta, allowing users to request an account or join via invitation, and includes AI features powered by Anthropic's Claude for recipe suggestions, with data shared under the provider's privacy policy.
image: https://dinnerbutton.com/opengraph-image
layout: provider
modified: '2026-11-18'
name: Dinner Button
nav: Providers
network: true
overview: 'Dinner Button is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Meal Planning, Pantry Management, Shopping list, and AI Integration.


  Dinner Button''s developer surface includes documentation, support, and 11 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 15.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.29
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 91.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dinner Button Domain Security
  slug: dinnerbutton-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dinner Button Vulnerability Disclosure
  slug: dinnerbutton-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dinnerbutton-com
tags:
- Company
- Meal Planning
- Pantry Management
- Shopping list
- AI Integration
- Beta
website: https://dinnerbutton.com
---
