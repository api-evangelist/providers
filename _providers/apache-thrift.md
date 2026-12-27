---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Thrift Interface Definition Language (IDL) is used to define data types and service interfaces in a language-neutral format. A .thrift file defines structs, enums, exceptions, typedefs, constants,
  name: Apache Thrift IDL
  slug: apache-thrift-idl
- description: The Thrift Server API provides server implementations for hosting Thrift services including TSimpleServer (single-threaded), TThreadedServer, TThreadPoolServer, and TNonblockingServer (async I/O). Thr
  name: Apache Thrift Server API
  slug: apache-thrift-server-api
artifact_total: 20
common:
- group: commercial
  href: https://artifacts.apis.io/apache-thrift/plans/apache-thrift-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-thrift-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-thrift/rate-limits/apache-thrift-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-thrift-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-thrift/finops/apache-thrift-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-thrift-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/apache/thrift/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apache/thrift/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/thrift/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/apache-thrift/security/apache-thrift-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-thrift-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-thrift/security/apache-thrift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-thrift-domain-security.yml
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/thrift
- group: docs
  title: ''
  type: Documentation
  url: https://thrift.apache.org/docs/
- group: start
  title: ''
  type: Portal
  url: https://thrift.apache.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://thrift.apache.org/tutorial/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://github.com/apache/thrift/releases
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/
- group: build
  title: Python Package
  type: SDKs
  url: https://pypi.org/project/thrift/
- group: build
  title: Java Maven Package
  type: SDKs
  url: https://search.maven.org/search?q=org.apache.thrift
- group: commercial
  href: https://artifacts.apis.io/apache-thrift/terms/apache-thrift-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apache-thrift-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/apache-thrift/data-license/apache-thrift-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-thrift-data-license.yml
created: '2026-03-16'
description: Apache Thrift is a software framework for scalable cross-language services development. It provides an interface definition language (IDL) and code generation engine for building RPC services that work efficiently across C++, Java, Python, PHP, Ruby, Erlang, Go, JavaScript, Node.js, Haskell, C#, Cocoa, Delphi, and many more languages. Originally developed at Facebook, Thrift is now an Apache Software Foundation top-level project used for high-performance internal microservices and APIs.
features:
- description: Generate client and server stubs for 20+ programming languages from a single IDL file.
  name: Cross-Language Code Generation
- description: Compact binary serialization (TCompactProtocol) for high-performance inter-service communication.
  name: Binary Serialization
- description: TSocket, TFramedTransport, TFileTransport, TZlibTransport, and TMemoryBuffer transports.
  name: Multiple Transports
- description: TBinaryProtocol, TCompactProtocol, TJSONProtocol, and TSimpleJSONProtocol serialization formats.
  name: Multiple Protocols
- description: Non-blocking async server (TNonblockingServer) for high-throughput service deployments.
  name: Async Server Support
- description: Optional and default fields enable backward-compatible schema evolution across service versions.
  name: Versioned Schema Evolution
finops:
- has_sources: false
  method: generated
  name: Apache Thrift Finops
  primary_unit: request
  service_category: API
  slug: apache-thrift-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-thrift.png
integrations:
- description: Cassandra uses Thrift (legacy) and CQL for client communication.
  name: Apache Cassandra
- description: HBase Thrift gateway for non-Java clients to access HBase.
  name: Apache HBase
- description: Hive Thrift server provides JDBC/ODBC access to Hive via Thrift protocol.
  name: Apache Hadoop
layout: provider
modified: '2026-04-19'
name: Apache Thrift
nav: Providers
network: true
overview: 'Apache Thrift is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Code Generation, Cross-Language, IDL, RPC, and Serialization.


  The Apache Thrift catalog on APIs.io includes 1 Spectral governance ruleset.


  Apache Thrift''s developer surface includes documentation, developer portal, getting-started guide, release notes, and 16 more developer resources.'
plans:
- name: Apache Thrift Plans Pricing
  plan_count: 3
  slug: apache-thrift-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 5
  name: Apache Thrift Rate Limits
  slug: apache-thrift-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Apache Thrift — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: apache-thrift-jsonschema-spectral-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    - against: base
      contribution: 7.46
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 25.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.47
  coverage:
    artifact_dirs: 11
    catalog_earned: 46.7
    catalog_earned_first_party: 0.0
    catalog_gap: 68.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 9.8
    contract_quality: 8.6
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 33.5
  provenance: null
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
screenshot: https://apis.io/screenshots/apache-thrift/apache-thrift-2026-06-20T172152.png
security:
- kind: domain-security
  name: Apache Thrift Domain Security
  slug: apache-thrift-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Thrift Vulnerability Disclosure
  slug: apache-thrift-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-thrift
tags:
- Code Generation
- Cross-Language
- IDL
- RPC
- Serialization
- Open Source
use_cases:
- description: High-performance binary RPC between internal microservices in polyglot environments.
  name: Internal Microservices
- description: Type-safe APIs that work identically across Java, Python, C++, and other languages.
  name: Cross-Language APIs
- description: Service mesh and distributed system communication with efficient binary serialization.
  name: Distributed Systems
website: https://www.apache.org/
---
