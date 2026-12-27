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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: NetDocuments provides a cloud‑based document and email management platform. The public support site lists product guides and workflows but no machine‑readable API specifications were found.
  name: NetDocuments API
  slug: netdocuments-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/netdocuments/well-known/netdocuments-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/netdocuments-well-known.yml
- group: other
  href: https://artifacts.apis.io/netdocuments/hosts/netdocuments-hosts.yml
  title: ''
  type: Hosts
  url: hosts/netdocuments-hosts.yml
- group: other
  href: https://artifacts.apis.io/netdocuments/vendors/netdocuments-vendors.yml
  title: ''
  type: Vendors
  url: vendors/netdocuments-vendors.yml
- group: build
  href: https://artifacts.apis.io/netdocuments/packages/netdocuments-packages.yml
  title: ''
  type: SDKs
  url: packages/netdocuments-packages.yml
- group: build
  href: https://artifacts.apis.io/netdocuments/packages/netdocuments-packages.yml
  title: ''
  type: Packages
  url: packages/netdocuments-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.netdocuments.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://support.netdocuments.com/s/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.netdocuments.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.netdocuments.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NetDocuments
- group: auth
  href: https://artifacts.apis.io/netdocuments/security/netdocuments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netdocuments-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://netdocuments.com/
- group: commercial
  href: https://artifacts.apis.io/netdocuments/terms/netdocuments-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/netdocuments-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/netdocuments/privacy/netdocuments-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/netdocuments-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/netdocuments/eligibility/netdocuments-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/netdocuments-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/netdocuments/data-license/netdocuments-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/netdocuments-data-license.yml
created: '2026-10-28'
description: NetDocuments provides cloud‑based document and email management solutions for legal firms and departments, offering secure storage, collaboration, AI‑driven context, and integration with Microsoft 365, Salesforce, and other enterprise tools. The platform emphasizes compliance, data governance, and advanced search capabilities to streamline legal workflows and improve productivity across organizations.
image: https://www.netdocuments.com/wp-content/uploads/2026/06/generic-OG.jpg
layout: provider
modified: '2026-10-28'
name: NetDocuments
nav: Providers
network: true
overview: 'NetDocuments is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Document Management, Email Management, Legal AI, Workflow Automation, and Integration.


  NetDocuments'' developer surface includes support, engineering blog, and 14 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.11
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.1
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/netdocuments/netdocuments-2026-11-03T140118.png
security:
- kind: domain-security
  name: NetDocuments Domain Security
  slug: netdocuments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: netdocuments
tags:
- Document Management
- Email Management
- Legal AI
- Workflow Automation
- Integration
- Security
website: https://netdocuments.com/
---
