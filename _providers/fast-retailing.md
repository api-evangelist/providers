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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/fast-retailing/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fast-retailing/conformance/fast-retailing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fast-retailing-conformance.yml
- group: other
  href: https://artifacts.apis.io/fast-retailing/hosts/fast-retailing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fast-retailing-hosts.yml
- group: other
  href: https://artifacts.apis.io/fast-retailing/vendors/fast-retailing-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fast-retailing-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fastretailing.com/eng/termsofuse/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fastretailing.com/eng/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.fastretailing.com/eng/ir/news/
- group: auth
  href: https://artifacts.apis.io/fast-retailing/security/fast-retailing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fast-retailing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fastretailing.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.fastretailing.com/eng/
- group: commercial
  href: https://artifacts.apis.io/fast-retailing/terms/fast-retailing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fast-retailing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fast-retailing/privacy/fast-retailing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fast-retailing-privacy-policy.yml
coverage:
  checked: '2026-10-13'
  detail: Fast Retailing provides corporate and consumer sites but no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://www.fastretailing.com
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: Fast Retailing is a global Japanese retail holding company, best known as the parent of Uniqlo, GU, Theory, and other apparel brands. It operates a vast network of clothing stores worldwide, focusing on innovative design, high-quality manufacturing, and efficient supply chain management. The company leverages technology and data-driven strategies to enhance customer experiences and streamline operations across its brands. Fast Retailing continues to expand its international presence while maintaining a commitment to sustainability and corporate responsibility.
layout: provider
modified: '2026-10-13'
name: Fast Retailing
nav: Providers
network: true
overview: 'Fast Retailing is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Apparel, Japan, and Uniqlo.


  Fast Retailing''s developer surface includes documentation and 11 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 15.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.92
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
    - japan-korea
  previous_composite: 14.9
  provenance:
    conformance: first-party
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fast-retailing/fast-retailing-2026-11-03T131853.png
security:
- kind: domain-security
  name: Fast Retailing Domain Security
  slug: fast-retailing-domain-security
  summary_line: TLSv1.2 · DMARC
slug: fast-retailing
tags:
- Company
- Retail
- Apparel
- Japan
- Uniqlo
- Global
website: https://www.fastretailing.com
---
