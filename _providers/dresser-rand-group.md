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
- group: other
  title: Siemens
  type: ParentCompany
  url: https://apis.io/providers/siemens/
- group: auth
  href: https://artifacts.apis.io/dresser-rand-group/security/dresser-rand-group-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dresser-rand-group-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dresser-rand-group/security/dresser-rand-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dresser-rand-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.siemens-energy.com/
- group: other
  title: ''
  type: Successor
  url: https://www.siemens-energy.com/global/en/home.html
coverage:
  checked: '2026-09-06'
  detail: Dresser-Rand's own domain still resolves but answers every path — root, /robots.txt and every /.well-known/ path alike — with one blanket 301 into a Siemens Energy marketing page that is itself a 404, and HTTPS on the host does not answer at all; the brand was absorbed by Siemens in 2015 and even its LinkedIn company page is now gone.
  evidence:
  - status: 301
    url: http://dresser-rand.com/.well-known/security.txt
  - status: 404
    url: https://www.siemens-energy.com/global/en/offerings/industrial-applications.html
  - status: 404
    url: https://www.linkedin.com/company/dresser-rand
  reason: defunct
  state: none
created: '2026-03-24'
description: Dresser-Rand Group was a global supplier of rotating equipment solutions to the worldwide oil, gas, petrochemical, and process industries. It was acquired by Siemens in 2015 and now operates as part of Siemens Energy.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dresser-rand-group.png
layout: provider
modified: '2026-09-06'
name: Dresser-Rand Group
nav: Providers
network: true
overview: Dresser-Rand Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Industrial, Oil and Gas, Rotating Equipment, and Energy.
press:
- date: ''
  title: Siemens Gets Greenlight on $7.8 Billion Buyout of Dresser ...
  url: https://www.oilandgas360.com/siemens-gets-greenlight-on-7-8-billion-buyout-of-dresser-rand/
- date: ''
  title: Dresser-Rand to Acquire Turbo Machines Field Services ...
  url: https://www.prnewswire.com/news-releases/dresser-rand-to-acquire-turbo-machines-field-services-pty-ltd-92217034.html
- date: ''
  title: Siemens buyout of Dresser-Rand set to face Feb. 13 review ...
  url: https://www.mlex.com/mlex/articles/2080153/siemens-buyout-of-dresser-rand-set-to-face-feb-13-review-deadline-in-eu
- date: ''
  title: How Will Siemens' Acquisition of Dresser-Rand Change ...
  url: https://www.ien.eu/article/how-will-siemens-acquisition-of-dresser-rand-change-the-competitive-landscape/?a=enquire
- date: ''
  title: Siemens in agreed $7.6 billion deal to buy Dresser-Rand
  url: https://www.reuters.com/article/technology/siemens-in-agreed-76-billion-deal-to-buy-dresser-rand-idUSKCN0HH0CM/
random_paper: 28
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 13.2
      score: 12.2
      weight: 0.15
    base: 5.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.02
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 9.5
  previous_composite: 5.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dresser-rand-group/dresser-rand-group-2026-06-20T180225.png
security:
- kind: domain-security
  name: Dresser-Rand Group Domain Security
  slug: dresser-rand-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Dresser-Rand Group Vulnerability Disclosure
  slug: dresser-rand-group-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dresser-rand-group
tags:
- Industrial
- Oil and Gas
- Rotating Equipment
- Energy
website: https://www.siemens-energy.com/
---
