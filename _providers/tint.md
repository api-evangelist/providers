---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Tint Agentic Access
  operation_count: 41
  slug: tint-agentic-access
  summary_line: 41 operations · 24 acting
api_count: 1
apis:
- baseURL: https://api.tint.ai/v2
  baseurl_source: declared
  description: Claims handling from FNOL through settlement.
  name: Tint Claims API
  slug: tint-claims-api
- baseURL: https://api.tint.ai/v2
  baseurl_source: declared
  description: Decision Engine decisions and Score Module scores.
  name: Tint Decisions API
  slug: tint-decisions-api
- baseURL: https://api.tint.ai/v2
  baseurl_source: declared
  description: Policy lifecycle and endorsements.
  name: Tint Policies API
  slug: tint-policies-api
- baseURL: https://api.tint.ai/v2
  baseurl_source: declared
  description: Insurance products (programs) and plans.
  name: Tint Programs API
  slug: tint-programs-api
- baseURL: https://api.tint.ai/v2
  baseurl_source: declared
  description: Questionnaire definitions attached to policies.
  name: Tint Questionnaires API
  slug: tint-questionnaires-api
- baseURL: https://api.tint.ai/v2
  baseurl_source: declared
  description: Rated plan quotes for a policy.
  name: Tint Quotes API
  slug: tint-quotes-api
artifact_total: 22
asyncapis:
- description: ''
  name: Tint Webhooks
  slug: tint-webhooks
collections:
- collection_type: open
  name: Tint Claims API
  slug: open-tint-claims-api
- collection_type: open
  name: Tint Claims Decisions API
  slug: open-tint-decisions-api
- collection_type: open
  name: Tint Claims Policies API
  slug: open-tint-policies-api
- collection_type: open
  name: Tint Claims Programs API
  slug: open-tint-programs-api
- collection_type: open
  name: Tint Claims Questionnaires API
  slug: open-tint-questionnaires-api
- collection_type: open
  name: Tint Claims Quotes API
  slug: open-tint-quotes-api
- collection_type: open
  name: Tint API
  slug: open-tint
common:
- group: design
  href: https://artifacts.apis.io/tint/rules/tint-rules.yml
  title: ''
  type: Spectral
  url: rules/tint-rules.yml
- group: design
  href: https://artifacts.apis.io/tint/vocabulary/tint-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tint-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tint/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tint/asyncapi/tint-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tint-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tint/conformance/tint-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tint-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tint/llms/tint-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tint-llms.txt
- group: agent
  href: https://artifacts.apis.io/tint/well-known/tint-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tint-well-known.yml
- group: other
  href: https://artifacts.apis.io/tint/hosts/tint-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tint-hosts.yml
- group: other
  href: https://artifacts.apis.io/tint/vendors/tint-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tint-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tint.ai/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://www.tint.ai/contact-support
- group: auth
  title: ''
  type: Security
  url: https://www.tint.ai/platform/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tint.ai/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.tint.ai/newsroom
- group: start
  title: ''
  type: Login
  url: https://www.tint.ai/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.tint.ai/platform/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tint.ai/getting-started/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.tint.ai/blog
- group: other
  href: https://artifacts.apis.io/tint/capabilities/tint-capability-edges.yml
  title: Tint Business Capability Map
  type: CapabilityMap
  url: capabilities/tint-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tint/agentic-access/tint-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tint-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tint/security/tint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tint-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tint/authentication/tint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tint-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tint-ai
- group: company
  title: ''
  type: Website
  url: https://www.tint.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tint.ai
- group: commercial
  href: https://artifacts.apis.io/tint/plans/tint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tint-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tint/rate-limits/tint-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tint-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tint/finops/tint-finops.yml
  title: ''
  type: FinOps
  url: finops/tint-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tint-ai/tint-ai.github.io
coverage:
  checked: '2026-12-11'
  detail: OpenAPI spec endpoints return 401 Unauthorized, requiring an API key.
  evidence:
  - status: 401
    url: https://api.tint.ai/openapi.json
  reason: auth-required
  state: gated
created: '2026-06-25'
description: Tint is a leading embedded protection and insurance-as-a-service platform that enables technology companies to quickly launch and manage comprehensive insurance programs through its Hermes platform, offering a unified Bearer‑authenticated REST API (v2) covering quoting, policy binding, lifecycle management, endorsements, claims handling, payments, and real‑time webhooks. provider whose Hermes platform lets tech platforms launch and operate embedded insurance programs. The Tint API v2 exposes programmatic quoting, binding, policy lifecycle management, endorsements, claims, payments, and webhooks under a single Bearer-authenticated REST surface at https://api.tint.ai/v2.
finops:
- has_sources: true
  method: generated
  name: Tint Finops
  primary_unit: ''
  service_category: Insurance and Financial Services
  slug: tint-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tint.png
layout: provider
modified: '2026-10-06'
name: Tint
nav: Providers
network: true
overview: 'Tint publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Claims API, Decisions API, Policies API, and 3 more. Tagged areas include Insurance, Embedded Insurance, Insurtech, Insurance As A Service, and Protection.


  The Tint catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Tint''s developer surface includes support, getting-started guide, engineering blog, authentication, documentation, and 24 more developer resources.'
plans:
- name: Tint Plans Pricing
  plan_count: 1
  slug: tint-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Tint Rate Limits
  slug: tint-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Tint API Rules
  rule_count: 52
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 2
  slug: tint-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.08
      facet: regulatory
      mean: 16.6
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.93
  coverage:
    artifact_dirs: 28
    catalog_earned: 46.8
    catalog_earned_first_party: 0.0
    catalog_gap: 68.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 35.6
    contract_quality: 51.5
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 44.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tint/tint-2026-09-02T163811.png
security:
- kind: authentication
  name: Tint Authentication
  slug: tint-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tint Domain Security
  slug: tint-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: tint-create-and-issue-policy
  slug: tint-create-and-issue-policy
  url: https://artifacts.apis.io/tint/skills/tint-create-and-issue-policy.md
slug: tint
tags:
- Insurance
- Embedded Insurance
- Insurtech
- Insurance As A Service
- Protection
website: https://www.tint.ai
---
