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
  band: human-only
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://getmodern.ai/security
- group: agent
  href: https://artifacts.apis.io/getmodern-ai/llms/getmodern-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getmodern-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/getmodern-ai/well-known/getmodern-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getmodern-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/getmodern-ai/hosts/getmodern-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getmodern-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/getmodern-ai/vendors/getmodern-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getmodern-ai-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getmodern.ai/
- group: auth
  title: ''
  type: Security
  url: https://getmodern.ai/security/
- group: auth
  href: https://artifacts.apis.io/getmodern-ai/security/getmodern-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/getmodern-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/getmodern-ai/security/getmodern-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getmodern-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getmodern.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getmodern.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getmodern.ai/terms
- group: start
  title: ''
  type: GettingStarted
  url: https://getmodern.ai/get-a-demo
- group: docs
  title: ''
  type: Documentation
  url: https://www.getmodern.ai/
- group: commercial
  href: https://artifacts.apis.io/getmodern-ai/terms/getmodern-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/getmodern-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/getmodern-ai/privacy/getmodern-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/getmodern-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/getmodern-ai/compliance/getmodern-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/getmodern-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/getmodern-ai/eligibility/getmodern-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/getmodern-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/getmodern-ai/ai-preferences/getmodern-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/getmodern-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/getmodern-ai/data-license/getmodern-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/getmodern-ai-data-license.yml
created: '2026-10-24'
description: Modern is an AI‑powered accounts‑receivable platform that automates the order‑to‑cash process for businesses. It connects to ERP, banking, and payment systems to collect invoices, manage disputes, and accelerate cash flow. The service offers automation templates, AI‑driven payment matching, and real‑time analytics, helping companies reduce days sales outstanding and free finance teams for higher‑value work. Backed by Y‑Combinator, Modern aims to modernize finance operations with end‑to‑end encryption and customizable workflows.
image: https://www.getmodern.ai/og.jpg
layout: provider
modified: '2026-10-24'
name: Modern
nav: Providers
network: true
overview: 'Modern is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Finance, Automation, and Accounts Receivable.


  Modern''s developer surface includes getting-started guide, documentation, and 18 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    base: 22.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.4
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getmodern-ai/getmodern-ai-2026-11-03T132734.png
security:
- kind: domain-security
  name: Modern Domain Security
  slug: getmodern-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Modern Trust Center
  slug: getmodern-ai-trust-center
  summary_line: GDPR
slug: getmodern-ai
tags:
- Company
- Artificial Intelligence
- Finance
- Automation
- Accounts Receivable
website: https://getmodern.ai
---
