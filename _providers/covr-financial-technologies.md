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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: Covr Financial Technologies does not publish a public machine‑readable API specification. The website provides product information and contact pages but no developer portal or OpenAPI document.
  name: Covr API
  slug: covr-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/covr-financial-technologies/hosts/covr-financial-technologies-hosts.yml
  title: ''
  type: Hosts
  url: hosts/covr-financial-technologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/covr-financial-technologies/vendors/covr-financial-technologies-vendors.yml
  title: ''
  type: Vendors
  url: vendors/covr-financial-technologies-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://covrtech.com/press/
- group: other
  title: ''
  type: Leadership
  url: https://covrtech.com/leadership/
- group: auth
  href: https://artifacts.apis.io/covr-financial-technologies/security/covr-financial-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/covr-financial-technologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://covrtech.com/
- group: docs
  title: ''
  type: Documentation
  url: https://covrtech.com/blog/
- group: company
  title: ''
  type: About
  url: https://covrtech.com/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://covrtech.com/privacy-policy-for-covr-financial-technologies-llc/
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://covrtech.com/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/covr-financial-technologies/terms/covr-financial-technologies-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/covr-financial-technologies-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/covr-financial-technologies/privacy/covr-financial-technologies-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/covr-financial-technologies-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/covr-financial-technologies/eligibility/covr-financial-technologies-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/covr-financial-technologies-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/covr-financial-technologies/ai-preferences/covr-financial-technologies-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/covr-financial-technologies-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/covr-financial-technologies/data-license/covr-financial-technologies-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/covr-financial-technologies-data-license.yml
coverage:
  checked: '2026-10-11'
  detail: Main website pages return HTML and a JavaScript challenge on some links, with no machine‑readable API spec discovered.
  evidence:
  - status: 404
    url: https://api.covrtech.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-11'
description: Covr Financial Technologies provides a digital insurance platform for financial institutions and advisors, simplifying life, long-term care, disability, and specialty insurance sales. The SaaS solution connects consumers with multiple carriers, offering personalization, speed, and choice, and serves over 30,000 financial advisors and 40 million consumers.
image: https://covrtech.com/wp-content/uploads/1-white.png
layout: provider
modified: '2026-10-11'
name: Covr Financial Technologies
nav: Providers
network: true
overview: 'Covr Financial Technologies is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurtech, Digital Insurance, Financial Services, and Software-as-a-Service.


  Covr Financial Technologies'' developer surface includes documentation and 14 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 16.6
      score: 7.0
      weight: 0.15
    base: 14.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.87
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 0.0
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/covr-financial-technologies/covr-financial-technologies-2026-11-03T125451.png
security:
- kind: domain-security
  name: Covr Financial Technologies Domain Security
  slug: covr-financial-technologies-domain-security
  summary_line: TLSv1.3 · DMARC
slug: covr-financial-technologies
tags:
- Company
- Insurtech
- Digital Insurance
- Financial Services
- Software-as-a-Service
website: https://covrtech.com/
---
