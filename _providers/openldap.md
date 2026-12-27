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
- description: LDAP v3 protocol interface provided by the slapd directory server for reading, writing, and managing hierarchical directory entries. Authentication is via simple bind, SASL mechanisms, or TLS client c
  name: OpenLDAP Directory Service
  slug: ldap-protocol
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/openldap/security/openldap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openldap-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openldap
- group: company
  title: ''
  type: Website
  url: https://www.openldap.org
- group: docs
  title: ''
  type: Documentation
  url: https://www.openldap.org/doc/
- group: other
  title: ''
  type: Download
  url: https://www.openldap.org/software/download/
- group: operate
  title: ''
  type: FAQ
  url: https://www.openldap.org/faq/
- group: other
  title: ''
  type: Mailing Lists
  url: https://www.openldap.org/lists/
- group: build
  title: ''
  type: Source Code
  url: https://git.openldap.org/openldap/openldap
created: '2026-05-11'
description: OpenLDAP is an open source implementation of the Lightweight Directory Access Protocol (LDAP) that provides directory server daemons, client libraries, and utilities for managing distributed directory services. The suite includes slapd (the standalone LDAP daemon), lloadd (a load balancer), protocol libraries, and command-line tools for searching, modifying, and administering directory data. OpenLDAP does not expose a REST API; access is via the LDAP protocol over TCP using SASL, simple bind, or TLS-secured authentication.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openldap.png
layout: provider
modified: '2026-05-11'
name: OpenLDAP
nav: Providers
network: true
overview: 'OpenLDAP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Directory Services, LDAP, Identity, Authentication, and Open Source.


  OpenLDAP''s developer surface includes documentation, FAQ, and 6 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 8.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.09
  coverage:
    artifact_dirs: 4
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 6.1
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
screenshot: https://apis.io/screenshots/openldap/openldap-2026-06-20T191011.png
security:
- kind: domain-security
  name: OpenLDAP Domain Security
  slug: openldap-domain-security
  summary_line: TLSv1.3 · DMARC
slug: openldap
tags:
- Directory Services
- LDAP
- Identity
- Authentication
- Open Source
- Infrastructure
website: https://www.openldap.org
---
