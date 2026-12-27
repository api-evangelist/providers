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
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: githunt-ai Agentic Access
  operation_count: 11
  slug: githunt-ai-agentic-access
  summary_line: 11 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.githunt.ai
  baseurl_source: declared
  description: The Briefs API from githunt-ai — 2 operation(s) for briefs.
  name: githunt-ai Briefs API
  phrasing_intents:
  - id: createBrief
    intent: Submit a sourcing brief to find developers
    question: How do I find developers in a region with certain skills without running dozens of searches?
  - id: getBrief
    intent: Check a sourcing brief's progress or result
    question: Has my sourcing brief finished yet, and what did it find?
  phrasing_ops: 2
  slug: githunt-ai-briefs-api
- baseURL: https://api.githunt.ai
  baseurl_source: declared
  description: The Lists API from githunt-ai — 3 operation(s) for lists.
  name: githunt-ai Lists API
  phrasing_intents:
  - id: addSeenLogins
    intent: Record logins on a seen list
    question: How do I mark GitHub logins as reviewed on a seen list?
  - id: removeSeenLogins
    intent: Remove logins from a seen list
    question: How do I take GitHub logins off a seen list?
  - id: getSeenList
    intent: List a seen list
    question: What logins are on a seen list?
  - id: deleteSeenList
    intent: Delete a seen list
    question: How do I delete a seen list and its entries?
  - id: claimSeenLogins
    intent: Claim logins for a brief
    question: How do I reserve GitHub logins for one search run?
  phrasing_ops: 5
  slug: githunt-ai-lists-api
- baseURL: https://api.githunt.ai
  baseurl_source: declared
  description: The Profile API from githunt-ai — 1 operation(s) for profile.
  name: githunt-ai Profile API
  phrasing_intents:
  - id: analyzeProfile
    intent: Run a deep profile analysis for a GitHub user
    question: How do I get a deep profile analysis for one GitHub developer?
  phrasing_ops: 1
  slug: githunt-ai-profile-api
- baseURL: https://api.githunt.ai
  baseurl_source: declared
  description: The Search API from githunt-ai — 1 operation(s) for search.
  name: githunt-ai Search API
  phrasing_intents:
  - id: searchDevelopers
    intent: Search GitHub developers by location, role and skills
    question: Can I find senior Python developers in Berlin?
  phrasing_ops: 1
  slug: githunt-ai-search-api
- baseURL: https://api.githunt.ai
  baseurl_source: declared
  description: The Users API from githunt-ai — 2 operation(s) for users.
  name: githunt-ai Users API
  phrasing_intents:
  - id: getDeveloper
    intent: Get a GitHub developer's profile
    question: How do I look up a GitHub user's profile by username?
  - id: getDeveloperEvidence
    intent: Get evidence for a developer's skills
    question: Can I see the typed evidence for a developer against specific skills?
  phrasing_ops: 2
  slug: githunt-ai-users-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/githunt-ai/capabilities/githunt-ai-capability-edges.yml
  title: githunt-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/githunt-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/githunt-ai/agentic-access/githunt-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/githunt-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/githunt-ai/rules/githunt-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/githunt-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/githunt-ai/json-ld/githunt-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/githunt-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/githunt-ai/vocabulary/githunt-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/githunt-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/githunt-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/githunt-ai/data-model/githunt-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/githunt-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/githunt-ai/conventions/githunt-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/githunt-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/githunt-ai/authentication/githunt-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/githunt-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/githunt-ai/errors/githunt-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/githunt-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/githunt-ai/conformance/githunt-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/githunt-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/githunt-ai/llms/githunt-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/githunt-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/githunt-ai/hosts/githunt-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/githunt-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/githunt-ai/vendors/githunt-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/githunt-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://githunt.ai/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.githunt.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.githunt.ai/api-docs
- group: auth
  href: https://artifacts.apis.io/githunt-ai/security/githunt-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/githunt-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://githunt.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://githunt.ai/api-docs
- group: company
  title: ''
  type: Blog
  url: https://githunt.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://githunt.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://githunt.ai/terms
- group: commercial
  href: https://artifacts.apis.io/githunt-ai/terms/githunt-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/githunt-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/githunt-ai/privacy/githunt-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/githunt-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/githunt-ai/eligibility/githunt-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/githunt-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/githunt-ai/ai-preferences/githunt-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/githunt-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/githunt-ai/data-license/githunt-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/githunt-ai-data-license.yml
created: '2026-10-30'
description: GitHunt AI is a platform that leverages AI to help companies find hidden developer talent on GitHub. By scanning over 100 million profiles in under five minutes, it matches developers to job requirements using stack‑matched criteria and natural‑language queries. Users can search via a web UI or integrate with AI assistants like Claude and ChatGPT to retrieve shortlists of top‑tier engineers across roles such as full‑stack, backend, frontend, DevOps, and mobile development. The service also offers hiring pages, talent reports, and a developer portal for API access.
image: https://githunt.ai/githunt-og-image.png
json_schemas:
- name: BriefRequest
  property_count: 3
  slug: githunt-ai-brief-request
- name: BriefStatusResponse
  property_count: 3
  slug: githunt-ai-brief-status-response
- name: ClaimResponse
  property_count: 3
  slug: githunt-ai-claim-response
- name: ListPageResponse
  property_count: 3
  slug: githunt-ai-list-page-response
- name: ListWriteResponse
  property_count: 3
  slug: githunt-ai-list-write-response
- name: Meta
  property_count: 2
  slug: githunt-ai-meta
- name: ProfileAnalyzeResponse
  property_count: 2
  slug: githunt-ai-profile-analyze-response
- name: SearchRequest
  property_count: 21
  slug: githunt-ai-search-request
- name: SearchResponse
  property_count: 3
  slug: githunt-ai-search-response
- name: UserResponse
  property_count: 2
  slug: githunt-ai-user-response
jsonld:
- class_count: 32
  name: Githunt Ai Context
  property_count: 146
  slug: githunt-ai-context
layout: provider
modified: '2026-10-30'
name: githunt-ai
nav: Providers
network: true
overview: 'githunt-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Briefs API, Lists API, Profile API, and 2 more. Tagged areas include Company, Artificial Intelligence, Talent, Recruiting, and Developers.


  The githunt-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  githunt-ai''s developer surface includes authentication, getting-started guide, documentation, engineering blog, and 24 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: githunt-ai API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: githunt-ai-rules
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.76
  coverage:
    artifact_dirs: 32
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 74.7
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.8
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
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/githunt-ai/githunt-ai-2026-11-03T132827.png
security:
- kind: authentication
  name: githunt-ai Authentication
  slug: githunt-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: githunt-ai Domain Security
  slug: githunt-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: search-developers
  slug: githunt-ai-search-developers
  url: https://artifacts.apis.io/githunt-ai/skills/githunt-ai-search-developers.md
slug: githunt-ai
tags:
- Company
- Artificial Intelligence
- Talent
- Recruiting
- Developers
website: https://githunt.ai/
---
