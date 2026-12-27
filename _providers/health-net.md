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
- group: auth
  href: https://artifacts.apis.io/health-net/security/health-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/health-net-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/health-net
- group: company
  title: ''
  type: Website
  url: https://www.healthnet.com
- group: other
  title: ''
  type: Parent Company
  url: https://www.centene.com
coverage:
  checked: 2026-12-19
  detail: Health Net provides health insurance services and does not expose a public API.
  evidence:
  - status: 200
    url: https://www.healthnet.com
  reason: not-a-software-company
  state: none
created: '2024-12-03'
description: Health Net is a managed care organization offering health benefits to individuals, families, businesses, and beneficiaries of government sponsored programs. Health Net is a wholly owned subsidiary of Centene Corporation, one of the largest managed care companies in the United States.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/health-net.png
layout: provider
modified: '2026-04-28'
name: Health Net
nav: Providers
network: true
overview: Health Net is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Health Insurance, Managed Care, Health Plans, and Fortune 500.
press:
- date: ''
  title: Health Net, Dignity Health and Vivant Health Partner to ...
  url: https://www.prnewswire.com/news-releases/health-net-dignity-health-and-vivant-health-partner-to-improve-patient-care-in-sacramento-hospitals-302431987.html
- date: ''
  title: November, 2024
  url: https://www.healthnet.com/content/dam/centene/healthnet/pdfs/broker/ca/general/hn-broker-news-now-11-2024.pdf
- date: ''
  title: Working Together To Preserve Patient Control
  url: https://americashealthcarefuture.org/what-we-are-for-working-together-to-preserve-patient-control/
- date: ''
  title: Health Net
  url: https://www.healthnet.com/content/dam/centene/healthnet/pdfs/broker/ca/general/hn-broker-news-now-01-2024.pdf
- date: ''
  title: Health promotion and prevention in the digital era
  url: https://eurohealthnet.eu/publication/eurohealthnet-annual-seminar-2026-health-promotion-and-prevention-in-the-digital-era/
random_paper: 2
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.78
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/health-net/health-net-2026-06-20T182555.png
security:
- kind: domain-security
  name: Health Net Domain Security
  slug: health-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: health-net
tags:
- Healthcare
- Health Insurance
- Managed Care
- Health Plans
- Fortune 500
website: https://www.healthnet.com
---
