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
  href: https://artifacts.apis.io/office-depot/hosts/office-depot-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/office-depot-hosts.yml
- group: other
  href: https://artifacts.apis.io/office-depot/vendors/office-depot-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/office-depot-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.officedepot.com/
- group: auth
  href: https://artifacts.apis.io/office-depot/security/office-depot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/office-depot-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/officedepot
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/office-depot
- group: company
  title: ''
  type: Website
  url: https://www.officedepot.com
- group: agent
  title: ''
  type: LlmsText
  url: https://office-depot.com/llms.txt
coverage:
  checked: '2026-12-22'
  detail: OpenAPI endpoint requires authentication, preventing public access.
  evidence:
  - status: 403
    url: https://api.officedepot.com/openapi.json
  reason: auth-required
  state: gated
created: '2024-01-15'
description: Office Depot is a leading provider of business products and services delivering workplace solutions through retail stores, e-commerce sites, and a dedicated business-to-business sales organization. It offers a wide range of office supplies, technology products, furniture, and services to help businesses operate efficiently. The company serves both individual consumers and corporate clients, providing solutions for workplace productivity, printing, and facility management across its extensive network of physical locations and online platforms.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/office-depot.png
layout: provider
modified: '2026-04-28'
name: Office Depot
nav: Providers
network: true
overview: 'Office Depot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Office Supplies, Retail, B2B, Fortune 500, and Office Solutions.


  Office Depot''s developer surface includes documentation and 7 more developer resources.'
press:
- date: ''
  title: HCLTech and The ODP Corporation Announce Agreement ...
  url: https://www.hcltech.com/press-releases/announcement/hcltech-and-odp-corporation-announce-agreement-it-and-digital
- date: ''
  title: ODP Corp. develops AI assistant for Office Depot, ...
  url: https://www.retaildive.com/news/odp-corp-ai-assistant-office-depot-office-max/725854/
- date: ''
  title: 'Another big company is going private: Office Depot in a ...'
  url: https://www.linkedin.com/posts/altmandaniel_another-big-company-is-going-private-office-activity-7376274528207015936-hHGw
- date: ''
  title: The ODP Corporation Enhances Customer Experience with ...
  url: https://investor.officedepot.com/news-releases/news-release-details/odp-corporation-enhances-customer-experience-gen-ai-data/
- date: ''
  title: The ODP Corporation Expands Collaboration with Microsoft to ...
  url: https://newsroom.officedepot.com/news-releases/news-release-details/odp-corporation-expands-collaboration-microsoft-leverage-power
random_paper: 5
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 8.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.09
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.8
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 2.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/office-depot/office-depot-2026-06-20T190628.png
security:
- kind: domain-security
  name: Office Depot Domain Security
  slug: office-depot-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: office-depot
tags:
- Office Supplies
- Retail
- B2B
- Fortune 500
- Office Solutions
website: https://www.officedepot.com
---
