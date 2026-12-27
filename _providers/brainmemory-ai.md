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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for Brain Memory platform as documented
  name: Brain Memory API
  slug: brain-memory-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/brainmemory-ai/conformance/brainmemory-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/brainmemory-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/brainmemory-ai/llms/brainmemory-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brainmemory-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/brainmemory-ai/well-known/brainmemory-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/brainmemory-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/brainmemory-ai/well-known/brainmemory-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brainmemory-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/brainmemory-ai/hosts/brainmemory-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brainmemory-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/brainmemory-ai/vendors/brainmemory-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brainmemory-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://brainmemory.ai/terms/
- group: auth
  title: ''
  type: Security
  url: https://brainmemory.ai/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://brainmemory.ai/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://brainmemory.ai/docs/
- group: company
  title: ''
  type: Blog
  url: https://brainmemory.ai/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://brainmemory.ai/docs/reference/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://brainmemory.ai/docs/getting-started/installation
- group: auth
  href: https://artifacts.apis.io/brainmemory-ai/security/brainmemory-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/brainmemory-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/brainmemory-ai/security/brainmemory-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brainmemory-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://brainmemory.ai/
- group: commercial
  href: https://artifacts.apis.io/brainmemory-ai/terms/brainmemory-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brainmemory-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brainmemory-ai/privacy/brainmemory-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brainmemory-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brainmemory-ai/eligibility/brainmemory-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brainmemory-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brainmemory-ai/ai-preferences/brainmemory-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brainmemory-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brainmemory-ai/data-license/brainmemory-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brainmemory-ai-data-license.yml
coverage:
  checked: '2026-11-03'
  detail: Documentation is public but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://brainmemory.ai/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: Brain Memory provides a hierarchical, file-system‑based memory system for AI coding agents. Inspired by human neuroscience, it offers deterministic recall, decay, and consolidation across many models and tools, with open‑source npm packages and a hosted MCP connector. The platform stores memories as readable Markdown files, enabling easy versioning, portability, and integration with Claude Code, OpenAI Codex, GitHub Copilot, Kilo, and more.
image: https://brainmemory.ai/opengraph-image?b26d321acc0f44ef
layout: provider
modified: '2026-11-02'
name: Brain Memory
nav: Providers
network: true
overview: 'Brain Memory is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, Agents, Open Source, and Neuroscience.


  Brain Memory''s developer surface includes documentation, engineering blog, API reference, getting-started guide, and 17 more developer resources.'
random_paper: 36
score:
  band: thin
  composite: 32.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 30.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.99
  coverage:
    artifact_dirs: 20
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 4.5
    contract_quality: 36.7
    developer_ergonomics: 30.2
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 32.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/brainmemory-ai/brainmemory-ai-2026-12-08T194742.png
security:
- kind: domain-security
  name: Brain Memory Domain Security
  slug: brainmemory-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Brain Memory Vulnerability Disclosure
  slug: brainmemory-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: brainmemory-ai
tags:
- Artificial Intelligence
- Memory
- Agents
- Open Source
- Neuroscience
website: https://brainmemory.ai/
---
