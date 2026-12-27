---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Ubuntu Agentic Access
  operation_count: 18
  slug: ubuntu-agentic-access
  summary_line: 18 operations · 2 acting
api_count: 3
apis:
- description: API for managing Ubuntu Pro subscriptions and entitlements, including security patches, compliance tooling, and extended security maintenance.
  name: Ubuntu Pro API
  slug: ubuntu-pro-api
- description: Access to Ubuntu package repositories and archive information via the Launchpad API's Ubuntu distribution endpoint.
  name: Ubuntu Archive API
  slug: ubuntu-archive-api
- description: Systems management API for Ubuntu servers enabling automated patch management, compliance reporting, and fleet monitoring for Ubuntu deployments.
  name: Landscape API
  slug: landscape-api
- description: Metal as a Service API for physical server provisioning, enabling automated bare-metal infrastructure management and cloud-like workflows.
  name: MAAS API
  slug: maas-api
- description: Application modeling and deployment API supporting automated deployment, scaling, and management of applications across clouds and bare metal.
  name: Juju API
  slug: juju-api
- baseURL: https://api.launchpad.net/1.0
  baseurl_source: declared
  description: Bug tracking and management
  name: Ubuntu Bugs API
  slug: ubuntu-bugs-api
- baseURL: https://api.snapcraft.io
  baseurl_source: contract
  description: Snap category listings
  name: Ubuntu Categories API
  slug: ubuntu-categories-api
- baseURL: https://api.launchpad.net/1.0
  baseurl_source: declared
  description: Ubuntu distribution resources
  name: Ubuntu Distributions API
  slug: ubuntu-distributions-api
- baseURL: https://api.snapcraft.io
  baseurl_source: contract
  description: Snap information and details
  name: Ubuntu Info API
  slug: ubuntu-info-api
- baseURL: https://api.snapcraft.io
  baseurl_source: contract
  description: Snap usage metrics
  name: Ubuntu Metrics API
  slug: ubuntu-metrics-api
- baseURL: https://ubuntu.com/security
  baseurl_source: contract
  description: Ubuntu Security Notices
  name: Ubuntu Notices API
  slug: ubuntu-notices-api
- baseURL: https://api.launchpad.net/1.0
  baseurl_source: declared
  description: Distribution package management
  name: Ubuntu Packages API
  slug: ubuntu-packages-api
- baseURL: https://api.launchpad.net/1.0
  baseurl_source: declared
  description: People and team resources
  name: Ubuntu People API
  slug: ubuntu-people-api
- baseURL: https://api.launchpad.net/1.0
  baseurl_source: declared
  description: Open-source project resources
  name: Ubuntu Projects API
  slug: ubuntu-projects-api
- baseURL: https://api.snapcraft.io
  baseurl_source: contract
  description: Snap update and refresh operations
  name: Ubuntu Refresh API
  slug: ubuntu-refresh-api
- baseURL: https://api.snapcraft.io
  baseurl_source: contract
  description: Snap search and discovery
  name: Ubuntu Search API
  slug: ubuntu-search-api
- baseURL: https://contracts.canonical.com/
  baseurl_source: declared
  description: CVE security vulnerabilities
  name: Ubuntu CV Es API
  slug: ubuntu-cves-api
artifact_total: 46
collections:
- collection_type: open
  name: Ubuntu Security CVE Bugs API
  slug: open-ubuntu-bugs-api
- collection_type: open
  name: Ubuntu Security CVE Bugs Categories API
  slug: open-ubuntu-categories-api
- collection_type: open
  name: Ubuntu Security CVE API
  slug: open-ubuntu-cve
- collection_type: open
  name: Ubuntu Security CVE Bugs CVEs API
  slug: open-ubuntu-cves-api
- collection_type: open
  name: Ubuntu Security CVE Bugs Distributions API
  slug: open-ubuntu-distributions-api
- collection_type: open
  name: Ubuntu Security CVE Bugs Info API
  slug: open-ubuntu-info-api
- collection_type: open
  name: Launchpad REST API
  slug: open-ubuntu-launchpad
- collection_type: open
  name: Ubuntu Security CVE Bugs Metrics API
  slug: open-ubuntu-metrics-api
- collection_type: open
  name: Ubuntu Security CVE Bugs Notices API
  slug: open-ubuntu-notices-api
- collection_type: open
  name: Ubuntu Security CVE Bugs Packages API
  slug: open-ubuntu-packages-api
- collection_type: open
  name: Ubuntu Security CVE Bugs People API
  slug: open-ubuntu-people-api
- collection_type: open
  name: Ubuntu Security CVE Bugs Projects API
  slug: open-ubuntu-projects-api
- collection_type: open
  name: Ubuntu Security CVE Bugs Refresh API
  slug: open-ubuntu-refresh-api
- collection_type: open
  name: Ubuntu Security CVE Bugs Search API
  slug: open-ubuntu-search-api
- collection_type: open
  name: Snap Store Devices API
  slug: open-ubuntu-snap-store
common:
- group: commercial
  href: https://artifacts.apis.io/ubuntu/plans/ubuntu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ubuntu-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ubuntu/rate-limits/ubuntu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ubuntu-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ubuntu/finops/ubuntu-finops.yml
  title: ''
  type: FinOps
  url: finops/ubuntu-finops.yml
- group: other
  href: https://artifacts.apis.io/ubuntu/capabilities/ubuntu-capability-edges.yml
  title: Ubuntu Business Capability Map
  type: CapabilityMap
  url: capabilities/ubuntu-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ubuntu/agentic-access/ubuntu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ubuntu-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ubuntu/security/ubuntu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ubuntu-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ubuntu/authentication/ubuntu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ubuntu-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/ubuntu-linux
created: '2024-01-15'
description: Collection of APIs and services provided by Canonical for Ubuntu and related products. Includes the Snap Store API for package management, Launchpad API for project hosting and bug tracking, Ubuntu Security CVE API for vulnerability intelligence, and enterprise services including Ubuntu Pro, MAAS, Juju, and Landscape.
examples:
- key_count: 2
  name: Ubuntu Cve List Example
  slug: ubuntu-cve-list-example
- key_count: 2
  name: Ubuntu Snap Search Example
  slug: ubuntu-snap-search-example
finops:
- has_sources: true
  method: generated
  name: Ubuntu Finops
  primary_unit: ''
  service_category: Operating System / Security Maintenance
  slug: ubuntu-finops
  template: false
image: https://assets.ubuntu.com/v1/29985a98-ubuntu-logo32.png
json_schemas:
- name: Ubuntu CVE
  property_count: 11
  slug: ubuntu-cve
- name: Snap Package
  property_count: 10
  slug: ubuntu-snap
json_structures:
- name: Ubuntu Snap Structure
  property_count: 0
  slug: ubuntu-snap-structure
jsonld:
- class_count: 8
  name: Ubuntu Context
  property_count: 18
  slug: ubuntu-context
layout: provider
modified: '2026-05-19'
name: Ubuntu
nav: Providers
network: true
overview: 'Ubuntu publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Bugs API, Categories API, Distributions API, and 14 more. Tagged areas include Cloud, Containers, DevOps, Enterprise, and Linux.


  The Ubuntu catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Ubuntu''s developer surface includes authentication and 7 more developer resources.'
plans:
- name: Ubuntu Plans Pricing
  plan_count: 3
  slug: ubuntu-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: Ubuntu Rate Limits
  slug: ubuntu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Ubuntu — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: ubuntu-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Ubuntu API Rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: ubuntu-rules
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.33
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.5
    catalog_earned_first_party: 0.0
    catalog_gap: 45.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 69.1
    developer_ergonomics: 24.4
    discoverability: 71.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ubuntu/ubuntu-2026-06-20T195936.png
security:
- kind: authentication
  name: Ubuntu Authentication
  slug: ubuntu-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ubuntu Domain Security
  slug: ubuntu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ubuntu
tags:
- Cloud
- Containers
- DevOps
- Enterprise
- Linux
- Security
- Ubuntu
- Package Management
- Open Source
website: https://ubuntu.com
---
