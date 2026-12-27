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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://a16z.com/security-policy
- group: auth
  href: https://artifacts.apis.io/andreessenhorowitz/well-known/andreessenhorowitz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/andreessenhorowitz-security.txt
- group: agent
  href: https://artifacts.apis.io/andreessenhorowitz/well-known/andreessenhorowitz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/andreessenhorowitz-well-known.yml
- group: other
  href: https://artifacts.apis.io/andreessenhorowitz/hosts/andreessenhorowitz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/andreessenhorowitz-hosts.yml
- group: other
  href: https://artifacts.apis.io/andreessenhorowitz/vendors/andreessenhorowitz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/andreessenhorowitz-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://a16z.com/team/
- group: auth
  href: https://artifacts.apis.io/andreessenhorowitz/security/andreessenhorowitz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/andreessenhorowitz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/andreessenhorowitz/security/andreessenhorowitz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/andreessenhorowitz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://a16z.com
- group: docs
  title: ''
  type: APIReference
  url: https://a16z.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://a16z.com/about
- group: operate
  title: ''
  type: Support
  url: https://a16z.com/supporting-the-open-source-ai-community/
- group: company
  title: ''
  type: Blog
  url: https://a16z.com/news-content
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/a16z
- group: commercial
  title: ''
  type: TermsOfService
  url: https://a16z.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://a16z.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/andreessenhorowitz/terms/andreessenhorowitz-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/andreessenhorowitz-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/andreessenhorowitz/privacy/andreessenhorowitz-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/andreessenhorowitz-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/andreessenhorowitz/data-license/andreessenhorowitz-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/andreessenhorowitz-data-license.yml
coverage:
  checked: 2026-09-24
  detail: Developer portal at https://a16z.com/enterprise/developer-tooling provides no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 301
    url: https://a16z.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-24'
description: Andreessen Horowitz (a16z) is a leading venture capital firm investing in technology companies across various sectors including AI, bio‑health, consumer, crypto, enterprise, fintech, and infrastructure. The firm publishes insights, research, and resources for founders and developers, and maintains a robust online presence with sections for portfolio, team, focus areas, news, and a dedicated developer portal offering guides, tooling insights, and API resources.
image: https://d1lamhf6l6yk6d.cloudfront.net/uploads/2026/03/a16z-Yoast-LI.png
layout: provider
modified: '2026-09-24'
name: Andreessenhorowitz
nav: Providers
network: true
overview: 'Andreessenhorowitz is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Venture Capital, Technology, Investment, Artificial Intelligence, and Bio-Health.


  Andreessenhorowitz''s developer surface includes API reference, getting-started guide, support, engineering blog, and 15 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 12.1
      score: 17.5
      weight: 0.15
    base: 18.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.4
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 60.7
    operational_transparency: 14.3
  previous_composite: 19.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/andreessenhorowitz/andreessenhorowitz-2026-10-11T094022.png
security:
- kind: domain-security
  name: Andreessenhorowitz Domain Security
  slug: andreessenhorowitz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Andreessenhorowitz Vulnerability Disclosure
  slug: andreessenhorowitz-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: andreessenhorowitz
tags:
- Venture Capital
- Technology
- Investment
- Artificial Intelligence
- Bio-Health
website: https://a16z.com
---
