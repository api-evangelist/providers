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
api_count: 1
apis:
- description: Built-in REST administration API exposed by the GlassFish Domain Administration Server (DAS) for managing domains, applications, JDBC and JMS resources, clusters, monitoring data, and configuration. S
  name: GlassFish REST Management API
  slug: rest-management-api
artifact_total: 2
common:
- group: operate
  title: ''
  type: Releases
  url: https://github.com/eclipse-ee4j/glassfish/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/eclipse-ee4j/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/eclipse-ee4j/glassfish/blob/main/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/glassfish/security/glassfish-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glassfish-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://glassfish.org
- group: docs
  title: ''
  type: Documentation
  url: https://glassfish.org/documentation.html
- group: other
  title: ''
  type: Downloads
  url: https://glassfish.org/download.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eclipse-ee4j
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/eclipse-ee4j/glassfish
- group: operate
  title: ''
  type: Issue Tracker
  url: https://github.com/eclipse-ee4j/glassfish/issues
- group: other
  title: ''
  type: Mailing List
  url: https://accounts.eclipse.org/mailing-list/glassfish-dev
- group: company
  title: ''
  type: Blog
  url: https://glassfish.org/
created: '2026-05-11'
description: Eclipse GlassFish is the open-source reference implementation of the Jakarta EE platform, formerly owned by Sun/Oracle and now stewarded by the Eclipse Foundation. GlassFish is a lightweight Java application server that ships a full Jakarta EE runtime (Servlet, JAX-RS, CDI, JPA, EJB, WebSocket, JMS, Concurrency, etc.) and exposes a built-in REST management API on the DAS (Domain Administration Server) for administering domains, applications, resources, monitoring data, and configuration. The management API is part of the server itself rather than a public hosted service.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/glassfish.png
layout: provider
modified: '2026-05-11'
name: Eclipse GlassFish
nav: Providers
network: true
overview: 'Eclipse GlassFish is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Application Server, Jakarta EE, Java EE, Open Source, and Eclipse Foundation.


  Eclipse GlassFish''s developer surface includes documentation, engineering blog, and 10 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 11.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.3
  coverage:
    artifact_dirs: 5
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 9.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glassfish/glassfish-2026-06-20T181901.png
security:
- kind: domain-security
  name: Eclipse GlassFish Domain Security
  slug: glassfish-domain-security
  summary_line: TLSv1.3 · HSTS
slug: glassfish
tags:
- Application Server
- Jakarta EE
- Java EE
- Open Source
- Eclipse Foundation
- Servlet Container
- Reference Implementation
website: https://glassfish.org
---
