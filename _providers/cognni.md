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
  href: https://artifacts.apis.io/cognni/hosts/cognni-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cognni-hosts.yml
- group: other
  href: https://artifacts.apis.io/cognni/vendors/cognni-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cognni-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cognni
- group: auth
  href: https://artifacts.apis.io/cognni/security/cognni-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cognni-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cognni.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.cognni.com/what-we-do
- group: company
  title: ''
  type: Blog
  url: https://www.cognni.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cognni.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cognni.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.cognni.com/contact-us
- group: commercial
  href: https://artifacts.apis.io/cognni/terms/cognni-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cognni-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cognni/privacy/cognni-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cognni-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cognni/eligibility/cognni-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cognni-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cognni/ai-preferences/cognni-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cognni-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cognni/data-license/cognni-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cognni-data-license.yml
coverage:
  checked: '2026-10-09'
  detail: Cognni's website provides product information but no developer program or public API documentation.
  evidence:
  - status: 200
    url: https://www.cognni.com/what-we-do
  reason: no-developer-program
  state: none
created: '2026-10-09'
description: Cognni provides a Knowledge Management Software and Insights Platform that centralizes, organizes, and makes actionable the vast amounts of knowledge within an organization. Leveraging generative AI, Cognni transforms raw data, research, and insights into usable information, enabling faster, data‑driven decisions. The platform offers features such as knowledge centralization, AI‑powered search, collaboration tools, and integration with existing data sources, helping enterprises break down silos and unlock the value of their collective intelligence.
image: http://static1.squarespace.com/static/65378c6c20872b1c0fdd9de3/t/65b398cbe1f0d036eb22a21b/1706268879319/Cognni+Sparkle+Woman+B+Corp+Image+1.PNG?format=1500w
layout: provider
modified: '2026-10-09'
name: Cognni
nav: Providers
network: true
overview: 'Cognni is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Knowledge Management, Generative AI, Enterprise Software, Collaboration, and Insights.


  Cognni''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 14.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.96
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 13.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cognni/cognni-2026-11-03T124800.png
security:
- kind: domain-security
  name: Cognni Domain Security
  slug: cognni-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cognni
tags:
- Knowledge Management
- Generative AI
- Enterprise Software
- Collaboration
- Insights
website: https://www.cognni.com
---
