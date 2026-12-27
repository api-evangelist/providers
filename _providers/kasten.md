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
  - '{''url'': ''https://kasten.io/'', ''status'': 301, ''note'': ''declared website redirects to https://www.veeam.com/products/cloud/kubernetes-data-protection.html — a different registrable domain (kasten.io -> veeam.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    cli: quarter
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
  score: 3.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  title: Veeam
  type: ParentCompany
  url: https://apis.io/providers/veeam/
- group: company
  title: ''
  type: Website
  url: https://kasten.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.kasten.io/latest/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.kasten.io/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.kasten.io/latest/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.kasten.io/latest/install/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kastenhq
- group: operate
  title: ''
  type: Support
  url: https://community.veeam.com/groups/kubernetes-korner-90
- group: start
  title: ''
  type: SignUp
  url: https://www.veeam.com/products/cloud/kubernetes-backup/download-trial.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.veeam.com/products/cloud/kubernetes-data-protection.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.veeam.com/legal/eula.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.veeam.com/privacy-notice.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.kasten.io/latest/releasenotes.html
- group: operate
  href: https://artifacts.apis.io/kasten/changelog/kasten-changelog.yml
  title: Kasten changelog (structured)
  type: ChangeLog
  url: changelog/kasten-changelog.yml
- group: design
  href: https://artifacts.apis.io/kasten/lifecycle/kasten-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kasten-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/kasten/authentication/kasten-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kasten-authentication.yml
- group: design
  href: https://artifacts.apis.io/kasten/conventions/kasten-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kasten-conventions.yml
- group: design
  href: https://artifacts.apis.io/kasten/conformance/kasten-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kasten-conformance.yml
- group: build
  href: https://artifacts.apis.io/kasten/packages/kasten-packages.yml
  title: ''
  type: Packages
  url: packages/kasten-packages.yml
- group: build
  href: https://artifacts.apis.io/kasten/cli/kasten-cli.yml
  title: ''
  type: CLI
  url: cli/kasten-cli.yml
- group: agent
  href: https://artifacts.apis.io/kasten/llms/kasten-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kasten-llms.txt
- group: auth
  href: https://artifacts.apis.io/kasten/security/kasten-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kasten-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/kasten/terms/kasten-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kasten-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kasten/eligibility/kasten-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kasten-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kasten/data-license/kasten-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kasten-data-license.yml
created: '2026-07-17'
description: Veeam Kasten (formerly Kasten K10) is an enterprise-grade, Kubernetes-native data protection platform. It delivers backup and recovery, disaster recovery, application mobility, ransomware resilience, and virtual-machine (KubeVirt) protection through policy-driven automation, and runs inside the customer's own Kubernetes cluster. Its programmable surface is a set of Kubernetes Custom Resources (policies, restore points, backup/restore/export actions) plus an in-cluster REST API served through the K10 gateway, authenticated with Kubernetes bearer tokens. Kasten was acquired by Veeam and its brand now sits under Veeam's Kubernetes data-protection line.
image: https://docs.kasten.io/img/docusaurus-social-card.jpg
layout: provider
modified: '2026-07-20'
name: Kasten
nav: Providers
network: true
overview: 'Kasten is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Kubernetes, Backup, and Disaster Recovery.


  Kasten''s developer surface includes documentation, API reference, getting-started guide, support, signup flow, pricing, changelog, and 18 more developer resources.'
random_paper: 6
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 26.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.44
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 27.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kasten/kasten-2026-07-25T223520.png
security:
- kind: authentication
  name: Kasten Authentication
  slug: kasten-authentication
  summary_line: http/oauth2/openIdConnect · 5 schemes
- kind: domain-security
  name: Kasten Domain Security
  slug: kasten-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kasten
tags:
- Company
- Cybersecurity
- Kubernetes
- Backup
- Disaster Recovery
- Data Protection
- Cloud-Native
- DevOps
website: https://kasten.io/
---
