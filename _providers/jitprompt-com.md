---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: jitprompt Agentic Access
  operation_count: 19
  slug: jitprompt-com-agentic-access
  summary_line: 19 operations · 10 acting
api_count: 1
apis:
- baseURL: https://app.jitprompt.com
  baseurl_source: declared
  description: The Account API from jitprompt — 2 operation(s) for account.
  name: jitprompt Account API
  slug: jitprompt-com-account-api
- baseURL: https://app.jitprompt.com
  baseurl_source: declared
  description: The Documents API from jitprompt — 5 operation(s) for documents.
  name: jitprompt Documents API
  slug: jitprompt-com-documents-api
- baseURL: https://app.jitprompt.com
  baseurl_source: declared
  description: The Pinned documents API from jitprompt — 3 operation(s) for pinned documents.
  name: jitprompt Pinned documents API
  slug: jitprompt-com-pinned-documents-api
- baseURL: https://app.jitprompt.com
  baseurl_source: declared
  description: The Versions API from jitprompt — 3 operation(s) for versions.
  name: jitprompt Versions API
  slug: jitprompt-com-versions-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/jitprompt-com/capabilities/jitprompt-com-capability-edges.yml
  title: jitprompt Business Capability Map
  type: CapabilityMap
  url: capabilities/jitprompt-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/jitprompt-com/agentic-access/jitprompt-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jitprompt-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/jitprompt-com/rate-limits/jitprompt-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jitprompt-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/jitprompt-com/rules/jitprompt-com-rules.yml
  title: ''
  type: Spectral
  url: rules/jitprompt-com-rules.yml
- group: design
  href: https://artifacts.apis.io/jitprompt-com/json-ld/jitprompt-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jitprompt-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/jitprompt-com/vocabulary/jitprompt-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jitprompt-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/jitprompt-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jitprompt-com/data-model/jitprompt-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jitprompt-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/jitprompt-com/authentication/jitprompt-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jitprompt-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/jitprompt-com/errors/jitprompt-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jitprompt-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jitprompt-com/conformance/jitprompt-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jitprompt-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jitprompt-com/llms/jitprompt-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jitprompt-com-llms.txt
- group: other
  href: https://artifacts.apis.io/jitprompt-com/hosts/jitprompt-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jitprompt-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jitprompt-com/vendors/jitprompt-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jitprompt-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.jitprompt.com/ui/signup
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.jitprompt.com/getting-started/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.jitprompt.com/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jitprompt
- group: auth
  href: https://artifacts.apis.io/jitprompt-com/security/jitprompt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jitprompt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jitprompt.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.jitprompt.com/
- group: company
  title: ''
  type: Blog
  url: https://www.jitprompt.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jitprompt.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jitprompt.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.jitprompt.com/product/#plans
created: '2026-11-12'
description: Jitprompt provides just-in-time instructions for AI agents, allowing them to upload documentation in various formats and retrieve concise, relevant sections on demand. The platform offers a developer portal, API reference, pricing details, a blog, and clear terms and privacy policies. It supports integration with Claude, OpenAI, Grok, LangChain, and other models via MCP tools, enabling dynamic skill updates and automated document handling.
image: https://www.jitprompt.com/og.png
json_schemas:
- name: Body_uploadDocument
  property_count: 2
  slug: jitprompt-com-body-upload-document
- name: Document
  property_count: 10
  slug: jitprompt-com-document
- name: Pins
  property_count: 4
  slug: jitprompt-com-pins
- name: Section
  property_count: 6
  slug: jitprompt-com-section
- name: Uploaded
  property_count: 3
  slug: jitprompt-com-uploaded
- name: Version
  property_count: 8
  slug: jitprompt-com-version
jsonld:
- class_count: 12
  name: Jitprompt Com Context
  property_count: 35
  slug: jitprompt-com-context
layout: provider
modified: '2026-11-12'
name: jitprompt
nav: Providers
network: true
overview: 'jitprompt publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Documents API, Pinned documents API, and 1 more. Tagged areas include Company.


  The jitprompt catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  jitprompt''s developer surface includes authentication, signup flow, getting-started guide, API reference, documentation, engineering blog, pricing, and 18 more developer resources.'
random_paper: 5
rate_limits:
- limit_count: 1
  name: jitprompt Rate Limits
  slug: jitprompt-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: jitprompt API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: jitprompt-com-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.68
  coverage:
    artifact_dirs: 25
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 74.9
    developer_ergonomics: 43.6
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jitprompt-com/jitprompt-com-2026-12-08T221843.png
security:
- kind: authentication
  name: jitprompt Authentication
  slug: jitprompt-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: jitprompt Domain Security
  slug: jitprompt-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: jitprompt-com-manage-pinned-documents
  slug: jitprompt-com-manage-pinned-documents
  url: https://artifacts.apis.io/jitprompt-com/skills/jitprompt-com-manage-pinned-documents.md
- name: jitprompt-com-manage-versions
  slug: jitprompt-com-manage-versions
  url: https://artifacts.apis.io/jitprompt-com/skills/jitprompt-com-manage-versions.md
- name: jitprompt-com-upload-and-retrieve-content
  slug: jitprompt-com-upload-and-retrieve-content
  url: https://artifacts.apis.io/jitprompt-com/skills/jitprompt-com-upload-and-retrieve-content.md
slug: jitprompt-com
tags:
- Company
website: https://jitprompt.com/
---
