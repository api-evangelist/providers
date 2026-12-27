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
    cli: half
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
  score: 5.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/threat-stack/security/threat-stack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/threat-stack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.f5.com/glossary/threat-stack
- group: other
  title: ''
  type: ProductPage
  url: https://www.f5.com/products/distributed-cloud-services
- group: docs
  title: ''
  type: Documentation
  url: https://clouddocs.f5.com/training/community/threat-stack/html/class2/Threat_Stack_API.html
- group: docs
  title: ''
  type: APIReference
  url: https://clouddocs.f5.com/training/community/threat-stack/html/class2/Threat_Stack_API.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/threatstack
- group: auth
  href: https://artifacts.apis.io/threat-stack/authentication/threat-stack-authentication.yml
  title: ''
  type: Authentication
  url: authentication/threat-stack-authentication.yml
- group: build
  href: https://artifacts.apis.io/threat-stack/packages/threat-stack-packages.yml
  title: ''
  type: Packages
  url: packages/threat-stack-packages.yml
- group: build
  href: https://artifacts.apis.io/threat-stack/packages/threat-stack-packages.yml
  title: ''
  type: SDKs
  url: packages/threat-stack-packages.yml
- group: build
  href: https://artifacts.apis.io/threat-stack/cli/threat-stack-cli.yml
  title: ''
  type: CLI
  url: cli/threat-stack-cli.yml
created: '2026-07-17'
description: Threat Stack was a Boston-based cloud security company providing full-stack cloud security observability, intrusion detection, and compliance monitoring for infrastructure and applications across cloud-native workloads including virtual machines, containers, and Kubernetes. Its platform combined rules and supervised machine learning to detect threats, vulnerabilities, and attacks in real time. Threat Stack exposed a RESTful V2 API (HAWK/HMAC authenticated) and trigger-based webhook alerts, along with first-party SDKs, a Go CLI, and configuration-management modules (Chef, Ansible, Puppet, Terraform, CloudFormation, Helm). The company was acquired by F5 in 2021 and the product is now F5 Distributed Cloud App Infrastructure Protection (AIP); the original threatstack.com and api.threatstack.com domains have been decommissioned.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/threat-stack.png
layout: provider
modified: '2026-07-21'
name: Threat Stack
nav: Providers
network: true
overview: 'Threat Stack is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Cloud Security, Cloud Monitoring, and Intrusion Detection.


  Threat Stack''s developer surface includes documentation, API reference, authentication, CLI, and 6 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/threat-stack/threat-stack-2026-09-02T163611.png
security:
- kind: authentication
  name: Threat Stack Authentication
  slug: threat-stack-authentication
  summary_line: hawk · 1 scheme
- kind: domain-security
  name: Threat Stack Domain Security
  slug: threat-stack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: threat-stack
tags:
- Company
- Security
- Cloud Security
- Cloud Monitoring
- Intrusion Detection
- Compliance
- Observability
- DevSecOps
- Containers
- Kubernetes
website: https://www.f5.com/glossary/threat-stack
---
