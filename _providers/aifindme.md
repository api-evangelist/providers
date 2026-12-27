---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: AI Find Me Agentic Access
  operation_count: 7
  slug: aifindme-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://aifindme.com
  baseurl_source: declared
  description: Search and fact cards
  name: AI Find Me Businesses API
  slug: aifindme-businesses-api
- baseURL: https://aifindme.com
  baseurl_source: declared
  description: Categories and cities
  name: AI Find Me Directory API
  slug: aifindme-directory-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/aifindme/capabilities/aifindme-capability-edges.yml
  title: AI Find Me Business Capability Map
  type: CapabilityMap
  url: capabilities/aifindme-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/aifindme/agentic-access/aifindme-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aifindme-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/aifindme/rules/aifindme-rules.yml
  title: ''
  type: Spectral
  url: rules/aifindme-rules.yml
- group: design
  href: https://artifacts.apis.io/aifindme/vocabulary/aifindme-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aifindme-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://aifindme.com/contact
- group: design
  href: https://artifacts.apis.io/aifindme/errors/aifindme-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aifindme-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aifindme/conformance/aifindme-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aifindme-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aifindme/llms/aifindme-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aifindme-llms.txt
- group: auth
  href: https://artifacts.apis.io/aifindme/well-known/aifindme-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aifindme-security.txt
- group: agent
  href: https://artifacts.apis.io/aifindme/well-known/aifindme-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aifindme-well-known.yml
- group: other
  href: https://artifacts.apis.io/aifindme/hosts/aifindme-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aifindme-hosts.yml
- group: other
  href: https://artifacts.apis.io/aifindme/vendors/aifindme-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aifindme-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://aifindme.com/login
- group: auth
  href: https://artifacts.apis.io/aifindme/security/aifindme-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aifindme-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aifindme/security/aifindme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aifindme-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aifindme.com
- group: docs
  title: ''
  type: Documentation
  url: https://aifindme.com/agents
- group: docs
  title: ''
  type: APIReference
  url: https://aifindme.com/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aifindme.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aifindme.com/privacy
- group: agent
  title: ''
  type: LLMS
  url: https://aifindme.com/llms.txt
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://aifindme.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://aifindme.com/.well-known/skills/index.json
created: '2026-12-04'
description: AI Find Me provides a free directory of businesses, primarily online shops, presenting each business on a single fact card compiled from the business’s own website. The service is openly accessible without API keys or sign‑in, allowing AI assistants to retrieve concise business information such as what the business does, contact details, and for shops, product listings, prices, delivery and return policies. It aims to enable AI agents like ChatGPT, Claude, or Gemini to answer consumer queries with up‑to‑date business facts.
image: https://aifindme.com/static/og.png?v=72e258240d
layout: provider
modified: '2026-12-04'
name: AI Find Me
nav: Providers
network: true
overview: 'AI Find Me publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Businesses API and Directory API. Tagged areas include Company, Directory, Artificial Intelligence, Business, and Free.


  The AI Find Me catalog on APIs.io includes 1 Spectral governance ruleset.


  AI Find Me''s developer surface includes documentation, API reference, and 21 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: AI Find Me API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: aifindme-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 37.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.66
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 53.9
    developer_ergonomics: 22.6
    discoverability: 83.9
    operational_transparency: 9.5
  previous_composite: 38.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/aifindme/aifindme-2026-12-08T092127.png
security:
- kind: domain-security
  name: AI Find Me Domain Security
  slug: aifindme-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AI Find Me Vulnerability Disclosure
  slug: aifindme-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: aifindme
  slug: aifindme-SKILL
  url: https://artifacts.apis.io/aifindme/skills/aifindme-SKILL.md
slug: aifindme
tags:
- Company
- Directory
- Artificial Intelligence
- Business
- Free
website: https://aifindme.com
---
