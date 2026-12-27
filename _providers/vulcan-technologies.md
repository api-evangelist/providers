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
- group: company
  title: ''
  type: Website
  url: https://vulcan.ai
- group: operate
  title: ''
  type: Support
  url: https://vulcan.ai/support
- group: company
  title: ''
  type: Blog
  url: https://vulcan.ai/resources
- group: company
  title: ''
  type: BlogRSS
  url: https://vulcan.ai/rss.xml
- group: company
  title: ''
  type: Careers
  url: https://vulcan.ai/jobs
- group: auth
  title: ''
  type: Security
  url: https://vulcan.ai/security
- group: auth
  title: ''
  type: Compliance
  url: https://vulcan.ai/fedramp
- group: auth
  href: https://artifacts.apis.io/vulcan-technologies/security/vulcan-technologies-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vulcan-technologies-trust-center.yml
- group: design
  href: https://artifacts.apis.io/vulcan-technologies/conformance/vulcan-technologies-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vulcan-technologies-conformance.yml
- group: operate
  href: https://artifacts.apis.io/vulcan-technologies/changelog/vulcan-technologies-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vulcan-technologies-changelog.yml
- group: agent
  href: https://artifacts.apis.io/vulcan-technologies/llms/vulcan-technologies-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vulcan-technologies-llms.txt
- group: auth
  href: https://artifacts.apis.io/vulcan-technologies/security/vulcan-technologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vulcan-technologies-domain-security.yml
- group: other
  href: https://artifacts.apis.io/vulcan-technologies/compliance/vulcan-technologies-compliance.yml
  title: ''
  type: Attestations
  url: compliance/vulcan-technologies-compliance.yml
created: '2026-07-17'
description: Vulcan Technologies builds frontier AI for law and government, headquartered in Austin, Texas and founded in 2025. Its flagship product, Justinian, is a legal AI agent that runs on roughly 157 billion records of American law and policy — including 13+ billion court records, every municipal code, and federal and state statutes, regulations, and active legislative sessions — planning research, drafting work product, and verifying and citing every claim against source. A second product, Trajan, is a government AI concierge for citizen services such as permits, registrations, and license renewals. Vulcan is FedRAMP Ready, runs in AWS GovCloud (US), and serves customers including the Virginia Office of Regulatory Management, the U.S. Department of Education, and South Carolina agencies. The company raised a $10.9M seed round (October 2025) co-led by General Catalyst and Cubit Capital, with participation from Y Combinator, SV Angel, and others. Vulcan is a product/agent company and
  does not currently publish a public developer API.
image: https://vulcan.ai/images/og/default.jpg
layout: provider
modified: '2026-07-21'
name: Vulcan Technologies
nav: Providers
network: true
overview: 'Vulcan Technologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal AI, Government, RegTech, and Regulatory Compliance.


  Vulcan Technologies'' developer surface includes support, engineering blog, changelog, and 10 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 13.3
      score: 23.8
      weight: 0.15
    base: 15.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.19
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: fedramp
    - jurisdiction: US
      standard: fisma
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vulcan-technologies/vulcan-technologies-2026-09-02T170324.png
security:
- kind: domain-security
  name: Vulcan Technologies Domain Security
  slug: vulcan-technologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Vulcan Technologies Trust Center
  slug: vulcan-technologies-trust-center
  summary_line: FedRAMP Ready
slug: vulcan-technologies
tags:
- Company
- Legal AI
- Government
- RegTech
- Regulatory Compliance
- Artificial Intelligence
- AI Agents
- FedRAMP
- Public Sector
website: https://vulcan.ai
---
