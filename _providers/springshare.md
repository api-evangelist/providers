---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/springshare/authentication/springshare-authentication.yml
  title: ''
  type: Authentication
  url: authentication/springshare-authentication.yml
- group: agent
  href: https://artifacts.apis.io/springshare/llms/springshare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/springshare-llms.txt
- group: other
  href: https://artifacts.apis.io/springshare/hosts/springshare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/springshare-hosts.yml
- group: other
  href: https://artifacts.apis.io/springshare/vendors/springshare-vendors.yml
  title: ''
  type: Vendors
  url: vendors/springshare-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.springshare.com/home
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.springshare.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://lounge.springshare.com/categories/release-notes
- group: company
  title: ''
  type: Blog
  url: https://blog.springshare.com
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/discourse/discourse-mcp#quick-start-release
- group: auth
  href: https://artifacts.apis.io/springshare/security/springshare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/springshare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://springshare.com
- group: other
  href: https://artifacts.apis.io/springshare/privacy/springshare-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/springshare-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://springshare.com/mcp
  - status: 403
    url: https://blog.springshare.com/mcp
  - status: 200
    url: https://springshare.com
  reason: no-developer-program
  state: none
created: '2026-10-14'
description: Springshare provides a suite of library services and tools, including LibGuides, LibCal, LibAnswers, LibWizard, and many others, to help libraries manage resources, engage patrons, and streamline operations. Their platform supports public, academic, K‑12, and special libraries, offering customizable solutions for content discovery, event scheduling, reference services, and analytics. Springshare’s products are designed to improve library workflows, enhance user experiences, and foster community engagement across a wide range of library environments.
image: https://www.springshare.com/assets/logo.png
layout: provider
modified: '2026-10-14'
name: Springshare
nav: Providers
network: true
overview: 'Springshare is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Library Services, Software-as-a-Service, Education, and Open Source.


  Springshare''s developer surface includes authentication, support, changelog, engineering blog, getting-started guide, and 7 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 18.4
      score: 12.6
      weight: 0.15
    base: 16.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.13
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 15.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/springshare/springshare-2026-11-03T143653.png
security:
- kind: authentication
  name: Springshare Authentication
  slug: springshare-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Springshare Domain Security
  slug: springshare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: springshare
tags:
- Company
- Library Services
- Software-as-a-Service
- Education
- Open Source
website: https://springshare.com
---
