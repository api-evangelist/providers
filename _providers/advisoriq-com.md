---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP (Machine-Readable API) server providing tools for CE requirements, calculations, compliance deadlines, webinars, and research.
  name: AdvisorIQ MCP
  slug: advisoriq-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/advisoriq-com/llms/advisoriq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/advisoriq-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/advisoriq-com/well-known/advisoriq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/advisoriq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/advisoriq-com/hosts/advisoriq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/advisoriq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/advisoriq-com/vendors/advisoriq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/advisoriq-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://advisoriq.com/signin/
- group: auth
  href: https://artifacts.apis.io/advisoriq-com/security/advisoriq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/advisoriq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://advisoriq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://advisoriq.com/mcp/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://advisoriq.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://advisoriq.com/privacy/
- group: other
  title: ''
  type: Standards
  url: https://advisoriq.com/standards/
- group: commercial
  href: https://artifacts.apis.io/advisoriq-com/terms/advisoriq-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/advisoriq-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/advisoriq-com/privacy/advisoriq-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/advisoriq-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/advisoriq-com/eligibility/advisoriq-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/advisoriq-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/advisoriq-com/ai-preferences/advisoriq-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/advisoriq-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/advisoriq-com/data-license/advisoriq-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/advisoriq-com-data-license.yml
created: '2026-10-31'
description: AdvisorIQ provides free, independent continuing education for U.S. financial advisors, offering live webinars, on-demand replays, and a comprehensive CE tracker. As of Oct 31 2026, it tracks CE requirements for 17 designations across 25 jurisdictions, delivering up-to-date compliance deadlines, designation-specific calculators, and a searchable directory of RIAs. All content is sponsored but remains editorially independent, with no product pitches. The platform also supplies research articles, succession resources, and tools to help advisors manage their practice.
layout: provider
modified: '2026-10-31'
name: AdvisorIQ
nav: Providers
network: true
overview: 'AdvisorIQ is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Financial Services, Continuing Education, CE Tracker, and Webinars.


  AdvisorIQ''s developer surface includes documentation and 15 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 18.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.94
  coverage:
    artifact_dirs: 25
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 80.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.9
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/advisoriq-com/advisoriq-com-2026-12-08T091301.png
security:
- kind: authentication
  name: AdvisorIQ Authentication
  slug: advisoriq-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AdvisorIQ Domain Security
  slug: advisoriq-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: advisoriq-com
tags:
- Education
- Financial Services
- Continuing Education
- CE Tracker
- Webinars
website: https://advisoriq.com/
---
