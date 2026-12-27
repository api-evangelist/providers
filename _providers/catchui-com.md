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
api_count: 1
apis:
- description: API for CatchUI UI pattern identification service
  name: CatchUI API
  slug: catchui-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/catchui-com/conventions/catchui-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/catchui-com-conventions.yml
- group: agent
  href: https://artifacts.apis.io/catchui-com/llms/catchui-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/catchui-com-llms.txt
- group: other
  href: https://artifacts.apis.io/catchui-com/hosts/catchui-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/catchui-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/catchui-com/vendors/catchui-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/catchui-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://catchui.com/guides/ui-icon-names
- group: auth
  href: https://artifacts.apis.io/catchui-com/security/catchui-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/catchui-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://catchui.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://catchui.com/guides/identify-ui-patterns-from-screenshot
- group: commercial
  title: ''
  type: TermsOfService
  url: https://catchui.com/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://catchui.com/legal/privacy.html
- group: operate
  title: ''
  type: Support
  url: https://catchui.com/about
- group: commercial
  href: https://artifacts.apis.io/catchui-com/terms/catchui-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/catchui-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/catchui-com/privacy/catchui-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/catchui-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/catchui-com/eligibility/catchui-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/catchui-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/catchui-com/ai-preferences/catchui-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/catchui-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/catchui-com/data-license/catchui-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/catchui-com-data-license.yml
coverage:
  checked: '2026-11-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite probing known API hosts.
  evidence:
  - status: 404
    url: https://api.catchui.com/openapi.json
  - status: 404
    url: https://catchui.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-04'
description: CatchUI is a bilingual UI pattern identifier and learning library that uses model‑assisted screenshot recognition to name UI elements. Users can upload interface screenshots, receive pattern names with evidence, and save cards to a personal library for spaced‑repetition learning. The service offers a free tier with limited scans and paid Pro plans for higher daily usage.
image: https://catchui.com/og.png
layout: provider
modified: '2026-11-04'
name: CatchUI
nav: Providers
network: true
overview: 'CatchUI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include UI, Design, Education, Artificial Intelligence, and Tool.


  CatchUI''s developer surface includes documentation, getting-started guide, support, and 13 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 18.4
      score: 5.5
      weight: 0.15
    base: 13.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.74
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 12.8
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CatchUI Domain Security
  slug: catchui-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: catchui-com
tags:
- UI
- Design
- Education
- Artificial Intelligence
- Tool
website: https://catchui.com/
---
