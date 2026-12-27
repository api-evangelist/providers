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
  type: BlogRSS
  url: https://www.prodigaltech.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.prodigaltech.com/
- group: company
  title: ''
  type: Blog
  url: https://www.prodigaltech.com/resources
- group: operate
  title: ''
  type: Support
  url: mailto:support@prodigaltech.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prodigaltech.com/term-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prodigaltech.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/prodigal/security/prodigal-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/prodigal-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.prodigaltech.com/
- group: auth
  href: https://artifacts.apis.io/prodigal/security/prodigal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prodigal-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/prodigal/well-known/prodigal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/prodigal-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/prodigal/terms/prodigal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prodigal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prodigal/privacy/prodigal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prodigal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prodigal/compliance/prodigal-compliance.yml
  title: ''
  type: Attestations
  url: compliance/prodigal-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/prodigal/data-license/prodigal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/prodigal-data-license.yml
created: '2026-07-17'
description: Prodigal is an AI company building purpose-built agents and intelligence for the loan-servicing and debt-collections industry. Its products include proAgent (end-to-end collections automation across voice and digital), PIE (an intelligence layer trained on more than half a billion consumer-finance interactions), proCollect (omnichannel digital orchestration), proScore (propensity-to-pay scoring from 500+ consumer attributes), proPay (an AI-native self-serve payment portal), proNotes (automated call notes), proInsight (QA automation, scorecards, and revenue analytics), and proAssist (real-time agent assistance). Prodigal serves auto finance, collections, healthcare revenue-cycle management, and lending, integrating with dialers and contact-center platforms such as Five9, Genesys, NICE, TCN, and DialConnect. It is backed by Accel and Menlo Ventures. Prodigal exposes no public developer API; this profile captures its identity, security posture, and compliance program.
image: https://cdn.prod.website-files.com/5fcb3bbf6fdac54bdd345a59/66f54623a3eac7d7e5edab8e_home.png
layout: provider
modified: '2026-10-06'
name: Prodigal
nav: Providers
network: true
overview: 'Prodigal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Artificial Intelligence, Debt Collections, and Loan Servicing.


  Prodigal''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 12.1
      score: 11.7
      weight: 0.15
    base: 15.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.1
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prodigal/prodigal-2026-09-02T152111.png
security:
- kind: domain-security
  name: Prodigal Domain Security
  slug: prodigal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Prodigal Trust Center
  slug: prodigal-trust-center
  summary_line: SOC 2, PCI DSS, HIPAA
slug: prodigal
tags:
- Company
- Enterprise
- Artificial Intelligence
- Debt Collections
- Loan Servicing
- Financial Services
- Contact Center
- Healthcare RCM
website: https://www.prodigaltech.com/
---
