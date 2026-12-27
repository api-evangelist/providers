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
    markdown_negotiation: true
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/paraglide/security/paraglide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paraglide-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.paraglide.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.paraglide.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paraglide.ai/legals/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paraglide.ai/legals/terms-and-conditions
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.paraglide.ai/
- group: auth
  href: https://artifacts.apis.io/paraglide/security/paraglide-trust-center.yml
  title: Trust center profile
  type: TrustCenter
  url: security/paraglide-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/paraglide/terms/paraglide-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paraglide-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paraglide/privacy/paraglide-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paraglide-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paraglide/compliance/paraglide-compliance.yml
  title: ''
  type: Attestations
  url: compliance/paraglide-compliance.yml
- group: other
  href: https://artifacts.apis.io/paraglide/eligibility/paraglide-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paraglide-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/paraglide/ai-preferences/paraglide-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/paraglide-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/paraglide/data-license/paraglide-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/paraglide-data-license.yml
created: '2026-07-17'
description: 'Paraglide is a British-Swedish AI company building autonomous agents that automate accounts receivable for high-volume B2B finance teams. Its agents handle two-way billing communication across the order-to-cash lifecycle: answering customer billing questions, chasing overdue invoices, resolving disputes and deductions, running collections, operating a supplier portal, and applying cash — integrating with ERPs, CRMs, and billing software to cut Days Sales Outstanding and improve cash flow. Founded in 2025 by Rasmus Areskoug and Andreas Astrom with offices in London and Malmo, Paraglide raised a $5M seed round led by Bessemer Venture Partners and DN Capital in January 2026. As of this profile the company is a product/agent platform with no public developer API, SDK, or documentation surface.'
image: https://framerusercontent.com/images/dh9pNs5aGY7X2qS02RjboeDKu2U.png
layout: provider
modified: '2026-07-20'
name: Paraglide
nav: Providers
network: true
overview: 'Paraglide is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Accounts Receivable, and Fintech.


  Paraglide''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.83
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/paraglide/paraglide-2026-08-07T191407.png
security:
- kind: domain-security
  name: Paraglide Domain Security
  slug: paraglide-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Paraglide Trust Center
  slug: paraglide-trust-center
  summary_line: trust center published
slug: paraglide
tags:
- Company
- Artificial Intelligence
- AI Agents
- Accounts Receivable
- Fintech
- Finance Automation
- Collection
- Order-to-Cash
website: https://www.paraglide.ai/
---
