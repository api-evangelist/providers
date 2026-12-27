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
  title: ''
  type: Leadership
  url: https://www.signatur.bio/team
- group: other
  href: https://artifacts.apis.io/signatur-biosciences/hosts/signatur-biosciences-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/signatur-biosciences-hosts.yml
- group: other
  href: https://artifacts.apis.io/signatur-biosciences/vendors/signatur-biosciences-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/signatur-biosciences-vendors.yml
- group: auth
  href: https://artifacts.apis.io/signatur-biosciences/security/signatur-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/signatur-biosciences-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.signatur.bio/
- group: company
  title: ''
  type: Newsroom
  url: https://www.signatur.bio/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.signatur.bio/privacy
- group: company
  title: ''
  type: Careers
  url: https://www.signatur.bio/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.signatur.bio/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/signatur-bio/
- group: other
  title: ''
  type: X
  url: https://twitter.com/SignaturBio
coverage:
  checked: '2026-12-23'
  detail: Signatur Biosciences sells (in development, "Not for Sale") qPCR diagnostic kits for breast cancer prognosis; www.signatur.bio has no developer, docs or API pages, api.signatur.bio does not resolve, and llms.txt returns 404.
  evidence:
  - status: 200
    url: https://www.signatur.bio/
  - status: 200
    url: https://www.signatur.bio/technology
  - status: 404
    url: https://www.signatur.bio/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Signatur Biosciences is a Y Combinator backed molecular diagnostics company with its laboratory in Liège, Belgium, developing PCR kits that condense complex RNA signatures into a single qPCR assay, so standard hospital qPCR machines can deliver precision diagnostics such as breast cancer prognosis (its first test, Signatur Breast) without sending samples to central reference laboratories. The company states its technology is in development and not for sale, and it publishes no public API, developer program or SDK.
image: https://www.signatur.bio/images/og-home.png
layout: provider
modified: '2026-12-23'
name: Signatur Biosciences
nav: Providers
network: true
overview: Signatur Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Diagnostics, Healthcare, and Molecular Diagnostics.
plans:
- name: Signatur Biosciences Plans Pricing
  plan_count: 0
  slug: signatur-biosciences-plans-pricing
random_paper: 1
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 6.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.79
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Signatur Biosciences Domain Security
  slug: signatur-biosciences-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: signatur-biosciences
tags:
- Company
- Biotechnology
- Diagnostics
- Healthcare
- Molecular Diagnostics
- Oncology
website: https://www.signatur.bio/
---
