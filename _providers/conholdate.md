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
    agent_skills: verified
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/conholdate/llms/conholdate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/conholdate-llms.txt
- group: other
  href: https://artifacts.apis.io/conholdate/hosts/conholdate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/conholdate-hosts.yml
- group: other
  href: https://artifacts.apis.io/conholdate/vendors/conholdate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/conholdate-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.conholdate.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://about.conholdate.com/legal/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.conholdate.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://about.conholdate.com/legal/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.conholdate.com/Developers
- group: company
  title: ''
  type: Blog
  url: https://blog.conholdate.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.conholdate.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/conholdate
- group: auth
  href: https://artifacts.apis.io/conholdate/security/conholdate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conholdate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://conholdate.com/
- group: commercial
  href: https://artifacts.apis.io/conholdate/terms/conholdate-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/conholdate-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/conholdate/privacy/conholdate-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/conholdate-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/conholdate/blog-generator-agent
coverage:
  checked: '2026-10-19'
  detail: Documentation pages are JavaScript-rendered shells preventing machine-readable spec discovery.
  evidence:
  - status: unreachable
    url: https://docs.conholdate.com/net
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-19'
description: Conholdate offers native file format and document processing SDKs for .NET and Java platforms. The SDKs enable developers to build applications that convert, edit, compare, merge, annotate, redact, and sign documents and images across more than 100 supported formats. Their products are used by software and consulting companies, banks, government organizations, and educational institutions worldwide.
layout: provider
modified: '2026-10-19'
name: Conholdate
nav: Providers
network: true
overview: 'Conholdate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include SDK, Document Processing, File Conversion, .NET, and Java.


  Conholdate''s developer surface includes engineering blog, documentation, and 14 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 17.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.31
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 51.8
    operational_transparency: 19.0
  previous_composite: 17.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/conholdate/conholdate-2026-11-03T125105.png
security:
- kind: domain-security
  name: Conholdate Domain Security
  slug: conholdate-domain-security
  summary_line: TLSv1.3 · DMARC
slug: conholdate
tags:
- SDK
- Document Processing
- File Conversion
- .NET
- Java
website: https://conholdate.com/
---
