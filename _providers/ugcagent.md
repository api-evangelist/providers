---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    mcp_server: verified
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
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Messages API from UGC Agent — 1 operation(s) for messages.
  name: UGC Agent Messages API
  slug: ugcagent-messages-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/ugcagent/mcp/ugcagent-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/ugcagent-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/ugcagent/plans/ugcagent-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ugcagent-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ugcagent/rules/ugcagent-rules.yml
  title: ''
  type: Spectral
  url: rules/ugcagent-rules.yml
- group: design
  href: https://artifacts.apis.io/ugcagent/conformance/ugcagent-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ugcagent-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ugcagent/llms/ugcagent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ugcagent-llms.txt
- group: other
  href: https://artifacts.apis.io/ugcagent/hosts/ugcagent-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ugcagent-hosts.yml
- group: other
  href: https://artifacts.apis.io/ugcagent/vendors/ugcagent-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ugcagent-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ugcagent.app/developers/api/
- group: auth
  href: https://artifacts.apis.io/ugcagent/security/ugcagent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ugcagent-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ugcagent.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ugcagent.app/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ugcagent.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://ugcagent.app/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ugcagent.app/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ugcagent.app/privacy/
- group: company
  title: ''
  type: Blog
  url: https://ugcagent.app/blog/
- group: commercial
  href: https://artifacts.apis.io/ugcagent/terms/ugcagent-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ugcagent-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ugcagent/privacy/ugcagent-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ugcagent-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ugcagent/eligibility/ugcagent-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ugcagent-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ugcagent/ai-preferences/ugcagent-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ugcagent-ai-preferences.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://ugcagent.app/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-12'
description: UGC Agent provides a data hub for user‑generated content (UGC) marketing, offering a searchable database of over 28,000 creators with contact details, tools for creator tracking, automated sourcing, and integration with AI agents. Brands can discover, engage, and manage creators across industries, leveraging features like super‑search, CRM, and payout tracking, all via a developer API for programmatic access.
image: https://ugcagent.app/og-image.png
layout: provider
modified: '2026-10-12'
name: UGC Agent
nav: Providers
network: true
overview: 'UGC Agent is listed with 1 API on the [APIs.io](https://apis.io/) network: Messages API. Tagged areas include Company, UGC, Marketing, Data, and Creators.


  The UGC Agent catalog on APIs.io includes 1 Spectral governance ruleset.


  UGC Agent''s developer surface includes documentation, API reference, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: UGC Agent Plans Pricing
  plan_count: 4
  slug: ugcagent-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: UGC Agent API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: ugcagent-rules
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.46
  coverage:
    artifact_dirs: 18
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 11.7
    developer_ergonomics: 27.9
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 29.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ugcagent/ugcagent-2026-11-03T145345.png
security:
- kind: domain-security
  name: UGC Agent Domain Security
  slug: ugcagent-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ugcagent
tags:
- Company
- UGC
- Marketing
- Data
- Creators
website: https://ugcagent.app/
---
