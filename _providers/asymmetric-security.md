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
  href: https://artifacts.apis.io/asymmetric-security/hosts/asymmetric-security-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asymmetric-security-hosts.yml
- group: other
  href: https://artifacts.apis.io/asymmetric-security/vendors/asymmetric-security-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asymmetric-security-vendors.yml
- group: auth
  href: https://artifacts.apis.io/asymmetric-security/security/asymmetric-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asymmetric-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.asymmetricsecurity.com/
- group: company
  title: ''
  type: Blog
  url: https://www.asymmetricsecurity.com/newsroom/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.asymmetricsecurity.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.asymmetricsecurity.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://www.asymmetricsecurity.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/asymmetric-security
- group: other
  title: ''
  type: X
  url: https://x.com/AsymmetricCyber
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AsymmetricSecurity
coverage:
  checked: '2026-12-09'
  detail: asymmetricsecurity.com is a DFIR services site (Services, Company, Newsroom, Careers, Contact) whose sitemap lists no docs, API or developer pages, api./docs. subdomains do not resolve, and its GitHub org holds no public repositories.
  evidence:
  - status: 200
    url: https://www.asymmetricsecurity.com/
  - status: 200
    url: https://www.asymmetricsecurity.com/sitemap.xml
  - status: 404
    url: https://www.asymmetricsecurity.com/llms.txt
  - status: 404
    url: https://www.asymmetricsecurity.com/.well-known/security.txt
  - status: 200
    url: https://api.github.com/orgs/AsymmetricSecurity/repos
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: Asymmetric Security describes itself as the first AI-native Digital Forensics and Incident Response (DFIR) company. It responds to live cyber incidents on behalf of its clients, pairing experienced forensic investigators with in-house AI systems to deliver root cause analysis, data exposure assessment, persistence review, containment guidance and post-incident threat hunts. It is a services firm and publishes no public API, SDK or developer program; it is backed by Susa Ventures.
image: https://www.asymmetricsecurity.com/og.png
layout: provider
modified: '2026-12-09'
name: Asymmetric Security
nav: Providers
network: true
overview: 'Asymmetric Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Incident Response, Digital Forensics, and DFIR.


  Asymmetric Security''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 8.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.1
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 7.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: Asymmetric Security Domain Security
  slug: asymmetric-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: asymmetric-security
tags:
- Company
- Cybersecurity
- Incident Response
- Digital Forensics
- DFIR
- Artificial Intelligence
- Security Services
website: https://www.asymmetricsecurity.com/
---
