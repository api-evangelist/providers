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
- group: other
  href: https://artifacts.apis.io/heliosintel-ai/hosts/heliosintel-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heliosintel-ai-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://heliosintel.ai/newsroom/what-is-a-policy-intelligence-platform
- group: auth
  href: https://artifacts.apis.io/heliosintel-ai/security/heliosintel-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heliosintel-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heliosintel.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.heliosintel.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.heliosintel.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.heliosintel.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HeliosIntel
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heliosintel.ai/legal-terms/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heliosintel.ai/legal-terms/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/heliosintel-ai/terms/heliosintel-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/heliosintel-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/heliosintel-ai/privacy/heliosintel-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/heliosintel-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/heliosintel-ai/eligibility/heliosintel-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/heliosintel-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/heliosintel-ai/ai-preferences/heliosintel-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/heliosintel-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/heliosintel-ai/data-license/heliosintel-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/heliosintel-ai-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: Developer portal at https://dev.heliosintel.ai/ serves a JavaScript‑rendered SPA with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://dev.heliosintel.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-29'
description: Helios provides sovereign AI solutions for critical government missions, offering policy monitoring, decision intelligence, and customizable deployment platforms. Their Proxi applications enable agencies to track legislation, regulations, and procurement signals, delivering sourced answers and briefing tools for modern governance. Helios focuses on secure, mission‑critical AI deployments for the United States.
image: https://framerusercontent.com/assets/6WyFFjMLdlO1paTOxy6CoSGqYYo.jpg
layout: provider
modified: '2026-10-29'
name: Helios
nav: Providers
network: true
overview: 'Helios is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Sovereign, Government, and Policy.


  Helios'' developer surface includes documentation, API reference, and 13 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.5
      facet: regulatory
      mean: 13.3
      score: 10.0
      weight: 0.15
    base: 12.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.22
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heliosintel-ai/heliosintel-ai-2026-11-03T133335.png
security:
- kind: domain-security
  name: Helios Domain Security
  slug: heliosintel-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: heliosintel-ai
tags:
- Company
- Artificial Intelligence
- Sovereign
- Government
- Policy
website: https://heliosintel.ai/
---
