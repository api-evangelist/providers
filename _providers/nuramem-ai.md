---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Unified memory and rule system API for AI agents, documented at https://nuramem.ai/docs/
  name: Nuramem API
  slug: nuramem-api
- baseURL: https://get.nuramem.ai
  baseurl_source: declared
  description: 'Nuramem API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Nuramem API
  slug: nuramem-ai-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/nuramem-ai/plans/nuramem-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nuramem-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nuramem-ai/rules/nuramem-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/nuramem-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/nuramem-ai/vocabulary/nuramem-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nuramem-ai-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/nuramem-ai/authentication/nuramem-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nuramem-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/nuramem-ai/conformance/nuramem-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nuramem-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/nuramem-ai/hosts/nuramem-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nuramem-ai-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://nuramem.ai/docs/get-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nuramem
- group: auth
  href: https://artifacts.apis.io/nuramem-ai/security/nuramem-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuramem-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nuramem.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://nuramem.ai/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://nuramem.ai/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nuramem.ai/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nuramem.ai/terms/
- group: operate
  title: ''
  type: HelpCenter
  url: https://nuramem.ai/help/
- group: operate
  title: ''
  type: Contact
  url: https://nuramem.ai/contact/
- group: company
  title: ''
  type: Investors
  url: https://nuramem.ai/investors/
created: '2026-11-19'
description: Nuramem provides a unified memory and rule system for AI agents, allowing users to save decisions, plans, and people across multiple AI platforms such as Claude, ChatGPT, Gemini, Copilot, and Cursor. The service offers free personal use with optional team plans, integrates via a simple connector URL, and emphasizes privacy with encryption and user-controlled data deletion. It aims to streamline workflow by ensuring every AI you interact with remembers your preferences and rules.
image: https://nuramem.ai/social/nuramem-og-1200x630-v2.png
layout: provider
modified: '2026-11-19'
name: Nuramem
nav: Providers
network: true
overview: 'Nuramem is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, Collaboration, Productivity, and Automation.


  The Nuramem catalog on APIs.io includes 1 Spectral governance ruleset.


  Nuramem''s developer surface includes authentication, getting-started guide, documentation, pricing, and 13 more developer resources.'
plans:
- name: Nuramem Plans Pricing
  plan_count: 3
  slug: nuramem-ai-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Nuramem API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: nuramem-ai-rules
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 31.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.14
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 13.5
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 32.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Nuramem Authentication
  slug: nuramem-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Nuramem Domain Security
  slug: nuramem-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: nuramem-ai
tags:
- Artificial Intelligence
- Memory
- Collaboration
- Productivity
- Automation
website: https://nuramem.ai/
---
