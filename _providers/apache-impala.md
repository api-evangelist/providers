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
  href: https://artifacts.apis.io/apache-impala/well-known/apache-impala-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apache-impala-www-security.txt
- group: auth
  href: https://artifacts.apis.io/apache-impala/well-known/apache-impala-apache-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apache-impala-apache-security.txt
- group: agent
  href: https://artifacts.apis.io/apache-impala/well-known/apache-impala-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apache-impala-well-known.yml
- group: other
  href: https://artifacts.apis.io/apache-impala/hosts/apache-impala-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apache-impala-hosts.yml
- group: other
  href: https://artifacts.apis.io/apache-impala/vendors/apache-impala-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apache-impala-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.apache.org/
- group: auth
  title: ''
  type: Security
  url: https://www.apache.org/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.apache.org/policies/privacy-policy-public.html
- group: auth
  href: https://artifacts.apis.io/apache-impala/security/apache-impala-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-impala-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-impala/security/apache-impala-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-impala-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://impala.apache.org/
- group: docs
  title: ''
  type: Documentation
  url: https://impala.apache.org/impala-docs.html
- group: company
  title: ''
  type: Blog
  url: https://impala.apache.org/blog/index.html
- group: operate
  title: ''
  type: Support
  url: https://impala.apache.org/community.html
coverage:
  checked: '2026-11-16'
  detail: Documentation provides HTML and PDF links but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract is published.
  evidence:
  - status: 200
    url: https://impala.apache.org/impala-docs.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Apache Impala is an open-source, native analytic database for low‑latency, high‑concurrency SQL queries on Hadoop and cloud storage. It integrates with Hive metadata, supports modern data formats like Iceberg, and provides enterprise‑grade security via Kerberos and Ranger. Impala enables fast BI‑style analytics across large datasets without data duplication, offering scalable performance for multitenant environments.
layout: provider
modified: '2026-11-15'
name: Apache Impala
nav: Providers
network: true
overview: 'Apache Impala is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Open Source, Analytics, Hadoop, and SQL.


  Apache Impala''s developer surface includes documentation, engineering blog, support, and 11 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 13.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.22
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apache-impala/apache-impala-2026-12-08T192351.png
security:
- kind: domain-security
  name: Apache Impala Domain Security
  slug: apache-impala-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Impala Vulnerability Disclosure
  slug: apache-impala-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-impala
tags:
- Company
- Open Source
- Analytics
- Hadoop
- SQL
website: https://impala.apache.org/
---
