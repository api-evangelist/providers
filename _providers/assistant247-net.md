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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: AssistAnt 24/7 Agentic Access
  operation_count: 6
  slug: assistant247-net-agentic-access
  summary_line: 6 operations
api_count: 2
apis:
- description: Read‑only public API providing access to the AssistAnt 24/7 directory of local service businesses.
  name: AssistAnt API
  slug: assistant-api
- baseURL: https://assistant247.net
  baseurl_source: declared
  description: The Appliances API from AssistAnt 24/7 — 1 operation(s) for appliances.
  name: AssistAnt 24/7 Appliances API
  slug: assistant247-net-appliances-api
- baseURL: https://assistant247.net
  baseurl_source: declared
  description: The AssistAnt Pro Directory API from AssistAnt 24/7 — 1 operation(s) for assistant pro directory.
  name: AssistAnt 24/7 AssistAnt Pro Directory API
  slug: assistant247-net-assistant-pro-directory-api
- baseURL: https://assistant247.net
  baseurl_source: declared
  description: The Pros API from AssistAnt 24/7 — 2 operation(s) for pros.
  name: AssistAnt 24/7 Pros API
  slug: assistant247-net-pros-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/assistant247-net/capabilities/assistant247-net-capability-edges.yml
  title: AssistAnt 24/7 Business Capability Map
  type: CapabilityMap
  url: capabilities/assistant247-net-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/assistant247-net/agentic-access/assistant247-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/assistant247-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/assistant247-net/rules/assistant247-net-rules.yml
  title: ''
  type: Spectral
  url: rules/assistant247-net-rules.yml
- group: design
  href: https://artifacts.apis.io/assistant247-net/json-ld/assistant247-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/assistant247-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/assistant247-net/vocabulary/assistant247-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/assistant247-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/assistant247-net/data-model/assistant247-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/assistant247-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/assistant247-net/errors/assistant247-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/assistant247-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/assistant247-net/conformance/assistant247-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/assistant247-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/assistant247-net/llms/assistant247-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/assistant247-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/assistant247-net/well-known/assistant247-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/assistant247-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/assistant247-net/hosts/assistant247-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/assistant247-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/assistant247-net/vendors/assistant247-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/assistant247-net-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://assistant247.net/platform/signup.html
- group: auth
  href: https://artifacts.apis.io/assistant247-net/authentication/assistant247-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/assistant247-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/assistant247-net/security/assistant247-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assistant247-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://assistant247.net/
- group: commercial
  title: ''
  type: Pricing
  url: https://assistant247.net/#pricing
- group: commercial
  title: ''
  type: Terms
  url: https://assistant247.net/terms
- group: commercial
  title: ''
  type: Privacy
  url: https://assistant247.net/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://assistant247.net/#pricing
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://assistant247.net/.well-known/agent-skills/index.json
created: '2026-11-02'
description: AssistAnt 24/7 is a local services marketplace connecting consumers with independent professionals across a wide range of trades, including appliance repair, plumbing, electrical, roofing, landscaping, and more. The platform offers a free directory of over 823,000 businesses, allowing users to find and hire vetted local pros, with options for AI‑assisted service selection. It emphasizes no chain affiliations, no lead‑selling, and no paid ranking, aiming to support small businesses and freelancers nationwide.
image: https://tnapplianceexchange.net/assistant-og.png
jsonld:
- class_count: 4
  name: Assistant247 Net Context
  property_count: 24
  slug: assistant247-net-context
layout: provider
modified: '2026-11-02'
name: AssistAnt 24/7
nav: Providers
network: true
overview: 'AssistAnt 24/7 publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Appliances API, AssistAnt Pro Directory API, Pros API, and 1 more. Tagged areas include Marketplace, Local Services, Home Repair, Freelancers, and Small Business.


  The AssistAnt 24/7 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AssistAnt 24/7''s developer surface includes signup flow, authentication, pricing, terms of service, privacy policy, and 16 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: AssistAnt 24/7 API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 1
  slug: assistant247-net-rules
score:
  band: thin
  composite: 32.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    base: 32.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.25
  coverage:
    artifact_dirs: 30
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 55.5
    developer_ergonomics: 17.9
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 32.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/assistant247-net/assistant247-net-2026-12-08T193049.png
security:
- kind: authentication
  name: AssistAnt 24/7 Authentication
  slug: assistant247-net-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: AssistAnt 24/7 Domain Security
  slug: assistant247-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: find-pros
  slug: assistant247-net-find-pros
  url: https://artifacts.apis.io/assistant247-net/skills/assistant247-net-find-pros.md
- name: get-appliance-knowledge
  slug: assistant247-net-get-appliance-knowledge
  url: https://artifacts.apis.io/assistant247-net/skills/assistant247-net-get-appliance-knowledge.md
- name: get-pro-profile
  slug: assistant247-net-get-pro-profile
  url: https://artifacts.apis.io/assistant247-net/skills/assistant247-net-get-pro-profile.md
- name: get-town-summary
  slug: assistant247-net-get-town-summary
  url: https://artifacts.apis.io/assistant247-net/skills/assistant247-net-get-town-summary.md
slug: assistant247-net
tags:
- Marketplace
- Local Services
- Home Repair
- Freelancers
- Small Business
website: https://assistant247.net/
---
