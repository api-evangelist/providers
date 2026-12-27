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
- description: Azimuth GRC offers the VALIDATOR platform with API access for compliance automation, as described on the developer page.
  name: Azimuth GRC API
  slug: azimuth-grc-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/azimuth-grc/llms/azimuth-grc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/azimuth-grc-llms.txt
- group: other
  href: https://artifacts.apis.io/azimuth-grc/hosts/azimuth-grc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/azimuth-grc-hosts.yml
- group: auth
  href: https://artifacts.apis.io/azimuth-grc/security/azimuth-grc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/azimuth-grc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.azimuthgrc.com
- group: company
  title: ''
  type: Blog
  url: https://www.azimuthgrc.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://www.azimuthgrc.com/val
- group: docs
  title: ''
  type: APIReference
  url: https://www.azimuthgrc.com/val
- group: start
  title: ''
  type: GettingStarted
  url: https://www.azimuthgrc.com/val-registration
- group: operate
  title: ''
  type: Support
  url: https://www.azimuthgrc.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.azimuthgrc.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.azimuthgrc.com/subscription-agreement
- group: start
  title: ''
  type: SignUp
  url: https://www.azimuthgrc.com/book-a-demo
- group: commercial
  href: https://artifacts.apis.io/azimuth-grc/terms/azimuth-grc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/azimuth-grc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/azimuth-grc/privacy/azimuth-grc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/azimuth-grc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/azimuth-grc/eligibility/azimuth-grc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/azimuth-grc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/azimuth-grc/ai-preferences/azimuth-grc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/azimuth-grc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/azimuth-grc/data-license/azimuth-grc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/azimuth-grc-data-license.yml
coverage:
  checked: '2026-09-27'
  detail: Developer pages are HTML with no machine‑readable OpenAPI or other contract discovered despite probing common spec URLs.
  evidence:
  - status: 0
    url: https://api.azimuthgrc.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-27'
description: Azimuth GRC provides automated compliance management software that transforms complex regulatory requirements into clear, actionable guidance. Their platform, VALIDATOR, offers real‑time monitoring, audit automation, and curated legal content to help organizations maintain continuous compliance across industries. With features like ROI calculators, detailed reporting, and integration capabilities, Azimuth GRC serves enterprises seeking to streamline governance, risk, and compliance processes.
image: https://irp.cdn-website.com/b6676fb3/dms3rep/multi/opt/Untitled+design+-+2025-05-08T154514.455-1920w.png
layout: provider
modified: '2026-09-27'
name: Azimuth GRC
nav: Providers
network: true
overview: 'Azimuth GRC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compliance, Governance, Risk Management, and Automation.


  Azimuth GRC''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, signup flow, and 11 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 21.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.11
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 21.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/azimuth-grc/azimuth-grc-2026-10-11T101322.png
security:
- kind: domain-security
  name: Azimuth GRC Domain Security
  slug: azimuth-grc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: azimuth-grc
tags:
- Company
- Compliance
- Governance
- Risk Management
- Automation
- Software-as-a-Service
website: https://www.azimuthgrc.com
---
