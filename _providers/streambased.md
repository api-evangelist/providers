---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.streambased.io/feed
- group: company
  title: ''
  type: Website
  url: https://streambased.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.streambased.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.streambased.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.streambased.io/get-started/what-can-i-do-with-streambased
- group: company
  title: ''
  type: Blog
  url: https://blog.streambased.io
- group: commercial
  title: ''
  type: Pricing
  url: https://streambased.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://streambased.io/free-trial
- group: operate
  title: ''
  type: Support
  url: https://streambased.io/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://streambased.io/legal-info-and-privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://streambased.io/legal-info-and-privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/streambased
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@streambased
- group: company
  title: ''
  type: Twitter
  url: https://x.com/streambasedio
- group: agent
  href: https://artifacts.apis.io/streambased/llms/streambased-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/streambased-llms.txt
- group: auth
  href: https://artifacts.apis.io/streambased/authentication/streambased-authentication.yml
  title: ''
  type: Authentication
  url: authentication/streambased-authentication.yml
- group: design
  href: https://artifacts.apis.io/streambased/conformance/streambased-conformance.yml
  title: ''
  type: Conformance
  url: conformance/streambased-conformance.yml
- group: auth
  href: https://artifacts.apis.io/streambased/security/streambased-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/streambased-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/streambased/security/streambased-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/streambased-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.google.com/document/d/1rEAs-06xQdE3Kqx-3iJBcDlknBR97aiD7l0OQfbg6mQ
- group: commercial
  href: https://artifacts.apis.io/streambased/terms/streambased-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/streambased-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/streambased/data-license/streambased-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/streambased-data-license.yml
created: '2026-07-17'
description: Streambased unifies Apache Kafka and Apache Iceberg into a single queryable view, making real-time streaming data and historical table data accessible together without copying data, building new pipelines, or changing existing tools. Its zero-copy architecture turns live Kafka topics into Iceberg tables queryable with SQL in milliseconds, while metadata, schema rules, and access controls carry over from Kafka to Iceberg for unified governance. The platform ships as Streambased Cloud (managed) and the Streambased Platform components I.S.K. (Iceberg Service for Kafka), K.S.I. (Kafka Service for Iceberg), Hyperstream, and Slipstream, and is consumed through the Apache Iceberg REST catalog interface and native Apache Kafka protocol using per-cluster API keys. Backed by Seedcamp.
image: https://cdn.prod.website-files.com/68e1207352dda659459cd236/69020db4e16a8cbebe7a6738_web.png
layout: provider
modified: '2026-10-06'
name: Streambased
nav: Providers
network: true
overview: 'Streambased is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Streaming, Apache Kafka, and Apache Iceberg.


  Streambased''s developer surface includes documentation, getting-started guide, engineering blog, pricing, signup flow, support, YouTube channel, and 15 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 25.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 15.1
      score: 28.7
      weight: 0.15
    base: 23.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.44
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 25.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/streambased/streambased-2026-09-02T161001.png
security:
- kind: authentication
  name: Streambased Authentication
  slug: streambased-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Streambased Domain Security
  slug: streambased-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Streambased Vulnerability Disclosure
  slug: streambased-vulnerability-disclosure
  summary_line: contact published
slug: streambased
tags:
- Company
- Data
- Streaming
- Apache Kafka
- Apache Iceberg
- Analytics
- Real-Time Data
- Data Lakehouse
- SQL
- Data Governance
website: https://streambased.io
---
