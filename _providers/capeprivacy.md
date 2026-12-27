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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/capeprivacy/hosts/capeprivacy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/capeprivacy-hosts.yml
- group: other
  href: https://artifacts.apis.io/capeprivacy/vendors/capeprivacy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/capeprivacy-vendors.yml
- group: build
  href: https://artifacts.apis.io/capeprivacy/packages/capeprivacy-packages.yml
  title: ''
  type: SDKs
  url: packages/capeprivacy-packages.yml
- group: build
  href: https://artifacts.apis.io/capeprivacy/packages/capeprivacy-packages.yml
  title: ''
  type: Packages
  url: packages/capeprivacy-packages.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://cape.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/capeprivacy
- group: auth
  href: https://artifacts.apis.io/capeprivacy/security/capeprivacy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/capeprivacy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://capeprivacy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cape.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://cape.ai/product
- group: docs
  title: ''
  type: APIReference
  url: https://cape.ai/security
- group: start
  title: ''
  type: GettingStarted
  url: https://cape.ai/solutions/loan-servicing
- group: operate
  title: ''
  type: Support
  url: https://cape.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://cape.ai/engineering-blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cape.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cape.ai/privacy-policy
- group: other
  href: https://artifacts.apis.io/capeprivacy/privacy/capeprivacy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/capeprivacy-privacy-policy.yml
created: '2026-10-20'
description: Capeprivacy provides AI-driven automation solutions for financial institutions, enabling banks and trust companies to process client instructions, loan servicing, risk operations, and compliance tasks with increased speed, accuracy, and auditability. Their platform, DirectiveIQ, leverages agentic AI to transform unstructured requests into structured, executable actions, reducing manual effort and errors while enhancing control and transparency for operations teams.
image: https://cape.ai/images/favicon.webp
layout: provider
modified: '2026-10-20'
name: Capeprivacy
nav: Providers
network: true
overview: 'Capeprivacy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Financial Services, Automation, and Banking.


  Capeprivacy''s developer surface includes pricing, documentation, API reference, getting-started guide, support, engineering blog, and 11 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 20.4
      score: 7.4
      weight: 0.15
    base: 21.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.69
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/capeprivacy/capeprivacy-2026-11-03T123202.png
security:
- kind: domain-security
  name: Capeprivacy Domain Security
  slug: capeprivacy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: capeprivacy
tags:
- Company
- Artificial Intelligence
- Financial Services
- Automation
- Banking
website: https://capeprivacy.com/
---
