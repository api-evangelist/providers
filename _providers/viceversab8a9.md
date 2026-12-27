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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Viceversab8a9 platform providing financing and marketing insights. Documentation is available at the developer portal.
  name: Viceversab8a9 API
  slug: viceversab8a9-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/viceversab8a9/conformance/viceversab8a9-conformance.yml
  title: ''
  type: Conformance
  url: conformance/viceversab8a9-conformance.yml
- group: agent
  href: https://artifacts.apis.io/viceversab8a9/well-known/viceversab8a9-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/viceversab8a9-well-known.yml
- group: other
  href: https://artifacts.apis.io/viceversab8a9/hosts/viceversab8a9-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/viceversab8a9-hosts.yml
- group: other
  href: https://artifacts.apis.io/viceversab8a9/vendors/viceversab8a9-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/viceversab8a9-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://goviceversa.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://goviceversa.com/privacy-policy/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.goviceversa.com/
- group: company
  title: ''
  type: Blog
  url: https://goviceversa.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/goViceversa
- group: auth
  href: https://artifacts.apis.io/viceversab8a9/security/viceversab8a9-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viceversab8a9-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://goviceversa.com
coverage:
  checked: '2026-12-26'
  detail: Developer portal provides HTML documentation but no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL specifications were found.
  evidence:
  - status: 200
    url: https://portal.goviceversa.com/viceversa
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Viceversab8a9 provides revenue‑based financing and marketing insights for businesses. It offers a platform that helps companies access capital based on future revenue projections, combined with data‑driven marketing tools. The service aims to simplify financing for growth‑stage firms while delivering actionable market intelligence to improve performance and customer acquisition. This description reflects the information presented on the official website and aligns with the company’s stated mission.
image: https://goviceversa.com/wp-content/uploads/2022/12/Sharing-cover-Homepage.jpg
layout: provider
modified: '2026-12-24'
name: Viceversab8a9
nav: Providers
network: true
overview: 'Viceversab8a9 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Revenue-Based Financing, Growth Capital, Working Capital, Digital Business, and Software-as-a-Service.


  Viceversab8a9''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 14.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.78
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Viceversab8a9 Domain Security
  slug: viceversab8a9-domain-security
  summary_line: TLSv1.3 · DMARC
slug: viceversab8a9
tags:
- Revenue-Based Financing
- Growth Capital
- Working Capital
- Digital Business
- Software-as-a-Service
- E-Commerce
- Subscription
- Marketplace
website: https://goviceversa.com
---
