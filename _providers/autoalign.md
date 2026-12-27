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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/autoalign/llms/autoalign-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autoalign-llms.txt
- group: other
  href: https://artifacts.apis.io/autoalign/hosts/autoalign-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autoalign-hosts.yml
- group: other
  href: https://artifacts.apis.io/autoalign/vendors/autoalign-vendors.yml
  title: ''
  type: Vendors
  url: vendors/autoalign-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.autoalign.ai/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.autoalign.ai/news
- group: auth
  href: https://artifacts.apis.io/autoalign/security/autoalign-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autoalign-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.autoalign.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.autoalign.ai/platform
- group: docs
  title: ''
  type: Documentation
  url: https://www.autoalign.ai/resources
- group: start
  title: ''
  type: GettingStarted
  url: https://www.autoalign.ai/book-a-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.autoalign.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.autoalign.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.autoalign.ai/contact
- group: commercial
  href: https://artifacts.apis.io/autoalign/terms/autoalign-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/autoalign-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/autoalign/privacy/autoalign-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/autoalign-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/autoalign/eligibility/autoalign-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/autoalign-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/autoalign/ai-preferences/autoalign-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/autoalign-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/autoalign/data-license/autoalign-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/autoalign-data-license.yml
created: '2026-10-19'
description: AutoAlign AI provides worker‑first industrial AI solutions that empower frontline workers with real‑time visual assistance, guided work instructions, hazard detection, and automatic documentation. Their platform integrates AI into smart glasses, tablets, and phones to capture tribal knowledge, improve safety, and increase productivity across industries such as automotive, aerospace, energy, and construction. By delivering step‑by‑step guidance and on‑demand answers, AutoAlign AI helps companies reduce errors, streamline processes, and enhance overall operational efficiency.
image: https://www.autoalign.ai/media/og-default.jpg
layout: provider
modified: '2026-10-19'
name: AutoAlign AI
nav: Providers
network: true
overview: 'AutoAlign AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Industrial, Frontline, and Automation.


  AutoAlign AI''s developer surface includes documentation, getting-started guide, support, and 15 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 20.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.32
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 20.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/autoalign/autoalign-2026-11-03T121358.png
security:
- kind: domain-security
  name: AutoAlign AI Domain Security
  slug: autoalign-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: autoalign
tags:
- Company
- Artificial Intelligence
- Industrial
- Frontline
- Automation
website: https://www.autoalign.ai/
---
