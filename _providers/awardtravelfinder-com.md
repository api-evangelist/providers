---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Award Travel Finder Agentic Access
  operation_count: 13
  slug: awardtravelfinder-com-agentic-access
  summary_line: 13 operations · 1 acting
api_count: 1
apis:
- baseURL: https://awardtravelfinder.com
  baseurl_source: declared
  description: The Agent API from Award Travel Finder — 1 operation(s) for agent.
  name: Award Travel Finder Agent API
  slug: awardtravelfinder-com-agent-api
- baseURL: https://awardtravelfinder.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Airlines API from Award Travel Finder — 1 operation(s) for airlines.
  name: Award Travel Finder Airlines API
  slug: awardtravelfinder-com-airlines-api
- baseURL: https://awardtravelfinder.com
  baseurl_source: declared
  description: The British Airways (Admin Only) API from Award Travel Finder — 3 operation(s) for british airways (admin only).
  name: Award Travel Finder British Airways (Admin Only) API
  slug: awardtravelfinder-com-british-airways-admin-only-api
- baseURL: https://awardtravelfinder.com
  baseurl_source: declared
  description: The Cathay Pacific API from Award Travel Finder — 3 operation(s) for cathay pacific.
  name: Award Travel Finder Cathay Pacific API
  slug: awardtravelfinder-com-cathay-pacific-api
- baseURL: https://awardtravelfinder.com
  baseurl_source: declared
  description: The Hotels API from Award Travel Finder — 5 operation(s) for hotels.
  name: Award Travel Finder Hotels API
  slug: awardtravelfinder-com-hotels-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/awardtravelfinder-com/capabilities/awardtravelfinder-com-capability-edges.yml
  title: Award Travel Finder Business Capability Map
  type: CapabilityMap
  url: capabilities/awardtravelfinder-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/awardtravelfinder-com/agentic-access/awardtravelfinder-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/awardtravelfinder-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/awardtravelfinder-com/plans/awardtravelfinder-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/awardtravelfinder-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/awardtravelfinder-com/rules/awardtravelfinder-com-rules.yml
  title: ''
  type: Spectral
  url: rules/awardtravelfinder-com-rules.yml
- group: design
  href: https://artifacts.apis.io/awardtravelfinder-com/vocabulary/awardtravelfinder-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/awardtravelfinder-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/awardtravelfinder-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/awardtravelfinder-com/components/awardtravelfinder-com-components.yml
  title: ''
  type: Components
  url: components/awardtravelfinder-com-components.yml
- group: auth
  href: https://artifacts.apis.io/awardtravelfinder-com/authentication/awardtravelfinder-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/awardtravelfinder-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/awardtravelfinder-com/errors/awardtravelfinder-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/awardtravelfinder-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/awardtravelfinder-com/conformance/awardtravelfinder-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/awardtravelfinder-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/awardtravelfinder-com/llms/awardtravelfinder-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/awardtravelfinder-com-llms.txt
- group: other
  href: https://artifacts.apis.io/awardtravelfinder-com/a2a/awardtravelfinder-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/awardtravelfinder-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/awardtravelfinder-com/well-known/awardtravelfinder-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/awardtravelfinder-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/awardtravelfinder-com/hosts/awardtravelfinder-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/awardtravelfinder-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/awardtravelfinder-com/vendors/awardtravelfinder-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/awardtravelfinder-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://awardtravelfinder.com/status
- group: docs
  title: ''
  type: Documentation
  url: https://awardtravelfinder.com/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://awardtravelfinder.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://awardtravelfinder.com/mcp/chatgpt
- group: docs
  title: ''
  type: APIReference
  url: https://awardtravelfinder.com/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AwardTravelFinder
- group: auth
  href: https://artifacts.apis.io/awardtravelfinder-com/security/awardtravelfinder-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/awardtravelfinder-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://awardtravelfinder.com/
- group: company
  title: ''
  type: Blog
  url: https://awardtravelfinder.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://awardtravelfinder.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://awardtravelfinder.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://awardtravelfinder.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://awardtravelfinder.com/contact
- group: commercial
  href: https://artifacts.apis.io/awardtravelfinder-com/terms/awardtravelfinder-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/awardtravelfinder-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/awardtravelfinder-com/privacy/awardtravelfinder-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/awardtravelfinder-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/awardtravelfinder-com/eligibility/awardtravelfinder-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/awardtravelfinder-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/awardtravelfinder-com/ai-preferences/awardtravelfinder-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/awardtravelfinder-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/awardtravelfinder-com/data-license/awardtravelfinder-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/awardtravelfinder-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/awardtravelfinder/mcp
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://awardtravelfinder.com/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://awardtravelfinder.com/openapi.json
  - status: 401
    url: https://awardtravelfinder.com/mcp
  - status: 200
    url: https://awardtravelfinder.com/
  reason: partner-login
  state: gated
created: '2026-11-02'
description: Award Travel Finder is an AI‑native award flight search platform that helps travelers find award seats and business‑class upgrades across 24 airline loyalty programs. Users can query award availability directly from Claude, ChatGPT, or Cursor agents, receiving real‑time results without needing to log into each airline. The service offers a free tier with limited searches and a paid plan for higher usage, and it respects user privacy by not storing conversation data for training.
finops:
- has_sources: true
  method: derived
  name: Award Travel Finder Finops
  primary_unit: ''
  service_category: ''
  slug: awardtravelfinder-com-finops
  template: true
image: https://og-image-api.merchantai.workers.dev/?subtitle=Award+Flight+Finder+%E2%80%94+Find+Award+Seats+with+AI+Agents&template=minimal&title=Award+Travel+Finder
layout: provider
modified: '2026-11-02'
name: Award Travel Finder
nav: Providers
network: true
overview: 'Award Travel Finder publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agent API, Airlines API, British Airways (Admin Only) API, and 2 more. Tagged areas include Travel, Awards, Artificial Intelligence, Flights, and Loyalty.


  The Award Travel Finder catalog on APIs.io includes 1 Spectral governance ruleset.


  Award Travel Finder''s developer surface includes authentication, documentation, getting-started guide, API reference, engineering blog, pricing, support, and 28 more developer resources.'
plans:
- name: Award Travel Finder Plans Pricing
  plan_count: 3
  slug: awardtravelfinder-com-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Award Travel Finder Rate Limits
  slug: awardtravelfinder-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Award Travel Finder API Rules
  rule_count: 51
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 4
  slug: awardtravelfinder-com-rules
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.63
  coverage:
    artifact_dirs: 43
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 55.3
    developer_ergonomics: 57.6
    discoverability: 83.9
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/awardtravelfinder-com/awardtravelfinder-com-2026-12-08T193520.png
security:
- kind: authentication
  name: Award Travel Finder Authentication
  slug: awardtravelfinder-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Award Travel Finder Domain Security
  slug: awardtravelfinder-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: awardtravelfinder-com
tags:
- Travel
- Awards
- Artificial Intelligence
- Flights
- Loyalty
website: https://awardtravelfinder.com/
---
