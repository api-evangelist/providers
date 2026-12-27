---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Veridical Tech, Inc. Agentic Access
  operation_count: 12
  slug: spmos-ai-agentic-access
  summary_line: 12 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.spmos.ai
  baseurl_source: declared
  description: The Health API from Veridical Tech, Inc., for health.
  name: Veridical Tech, Inc. Health API
  slug: spmos-ai-health-api
- baseURL: https://api.spmos.ai
  baseurl_source: declared
  description: The Livez API from Veridical Tech, Inc., for livez.
  name: Veridical Tech, Inc. Livez API
  slug: spmos-ai-livez-api
- baseURL: https://api.spmos.ai
  baseurl_source: declared
  description: The Messages API from Veridical Tech, Inc., for messages.
  name: Veridical Tech, Inc. Messages API
  slug: spmos-ai-messages-api
- baseURL: https://api.spmos.ai
  baseurl_source: declared
  description: The Readyz API from Veridical Tech, Inc., for readyz.
  name: Veridical Tech, Inc. Readyz API
  slug: spmos-ai-readyz-api
- baseURL: https://api.spmos.ai
  baseurl_source: declared
  description: The Responses API from Veridical Tech, Inc., for responses.
  name: Veridical Tech, Inc. Responses API
  slug: spmos-ai-responses-api
- baseURL: https://api.spmos.ai
  baseurl_source: declared
  description: The Spm API from Veridical Tech, Inc., for spm.
  name: Veridical Tech, Inc. Spm API
  slug: spmos-ai-spm-api
- baseURL: https://api.spmos.ai
  baseurl_source: declared
  description: The .well Known API from Veridical Tech, Inc., for .well known.
  name: Veridical Tech, Inc. .well Known API
  slug: spmos-ai-well-known-api
- baseURL: https://api.spmos.ai
  baseurl_source: declared
  description: The Chat Completions API from Veridical Tech, Inc., for chat completions.
  name: Veridical Tech, Inc. Chat Completions API
  slug: spmos-ai-chat-completions-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/spmos-ai/capabilities/spmos-ai-capability-edges.yml
  title: Veridical Tech, Inc. Business Capability Map
  type: CapabilityMap
  url: capabilities/spmos-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/spmos-ai/agentic-access/spmos-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spmos-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/spmos-ai/rate-limits/spmos-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spmos-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spmos-ai/plans/spmos-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spmos-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/spmos-ai/rules/spmos-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/spmos-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/spmos-ai/json-ld/spmos-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spmos-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/spmos-ai/vocabulary/spmos-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spmos-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/spmos-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/spmos-ai/data-model/spmos-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spmos-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/spmos-ai/conventions/spmos-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/spmos-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/spmos-ai/conventions/spmos-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spmos-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/spmos-ai/authentication/spmos-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spmos-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/spmos-ai/errors/spmos-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spmos-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spmos-ai/conformance/spmos-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spmos-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spmos-ai/llms/spmos-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spmos-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/spmos-ai/well-known/spmos-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spmos-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/spmos-ai/hosts/spmos-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spmos-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/spmos-ai/vendors/spmos-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spmos-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/spmos-ai/packages/spmos-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/spmos-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/spmos-ai/packages/spmos-ai-packages.yml
  title: ''
  type: Packages
  url: packages/spmos-ai-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.spmos.ai/changelog
- group: auth
  href: https://artifacts.apis.io/spmos-ai/security/spmos-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spmos-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spmos.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.spmos.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spmos.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.spmos.ai/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VeridicalTech
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.spmos.ai/plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.spmos.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.spmos.ai/privacy
created: '2026-11-26'
description: Veridical Tech, Inc. develops the StellarPath Memory Operating System (SPMOS) and its product SPM-Polaris, a governed long‑term memory layer for AI agents. The platform provides evidence‑gated recall, deterministic context compression, provenance controls, and signed request receipts, enabling enterprises to integrate memory without exposing underlying models. It offers hosted and local proxy deployments, robust tenant isolation, and detailed audit trails, positioning SPMOS as a secure, transparent memory service for AI applications.
image: https://spmos.ai/orbit-light-transparent.png
jsonld:
- class_count: 2
  name: Spmos Ai Context
  property_count: 6
  slug: spmos-ai-context
layout: provider
modified: '2026-11-26'
name: Veridical Tech, Inc.
nav: Providers
network: true
overview: 'Veridical Tech, Inc. publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Health API, Livez API, Messages API, and 5 more. Tagged areas include Artificial Intelligence, Memory, Governance, Enterprise, and Long Term.


  The Veridical Tech, Inc. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Veridical Tech, Inc.''s developer surface includes authentication, changelog, documentation, getting-started guide, pricing, and 25 more developer resources.'
plans:
- name: Veridical Tech, Inc. Plans Pricing
  plan_count: 4
  slug: spmos-ai-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 3
  name: Veridical Tech, Inc. Rate Limits
  slug: spmos-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Veridical Tech, Inc. API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: spmos-ai-rules
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.8
  coverage:
    artifact_dirs: 24
    catalog_earned: 71.8
    catalog_earned_first_party: 24.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 42.7
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 46.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Veridical Tech, Inc. Authentication
  slug: spmos-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Veridical Tech, Inc. Domain Security
  slug: spmos-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: chat
  slug: spmos-ai-chat
  url: https://artifacts.apis.io/spmos-ai/skills/spmos-ai-chat.md
slug: spmos-ai
tags:
- Artificial Intelligence
- Memory
- Governance
- Enterprise
- Long Term
website: https://spmos.ai/
---
