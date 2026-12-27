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
api_count: 6
apis:
- description: The cert-manager API extends the Kubernetes API with custom resources including Certificate, Issuer, ClusterIssuer, CertificateRequest, and Order. These resources allow declarative management of TLS c
  name: cert-manager Kubernetes API
  slug: cert-manager-api
- description: cmctl is the command-line tool for managing cert-manager resources. It provides commands for checking certificate status, manually triggering renewals, approving or denying certificate requests, and c
  name: cert-manager CLI (cmctl)
  slug: cmctl-cli
- description: trust-manager is a cert-manager companion project for managing TLS trust bundles in Kubernetes and OpenShift clusters. It distributes CA bundles via a Bundle custom resource to namespaces and workload
  name: trust-manager
  slug: trust-manager
- description: 'approver-policy is a cert-manager policy plugin that automatically approves or denies CertificateRequest resources based on defined CertificateRequestPolicy custom resources. It provides fine-grained '
  name: cert-manager approver-policy
  slug: approver-policy
- description: csi-driver is a Kubernetes Container Storage Interface plugin that works alongside cert-manager to seamlessly request and mount certificate key pairs as ephemeral volumes directly into pods. It enable
  name: cert-manager csi-driver
  slug: csi-driver
- description: csi-driver-spiffe is a Kubernetes CSI plugin that works alongside cert-manager to transparently deliver SPIFFE SVIDs as X.509 certificate key pairs to mounted pods using ephemeral volumes. It allows a
  name: cert-manager csi-driver-spiffe
  slug: csi-driver-spiffe
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/cert-manager/plans/cert-manager-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cert-manager-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cert-manager/rate-limits/cert-manager-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cert-manager-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cert-manager/finops/cert-manager-finops.yml
  title: ''
  type: FinOps
  url: finops/cert-manager-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/cert-manager/cert-manager/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/cert-manager/cert-manager/blob/master/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/cert-manager/cert-manager/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/cert-manager/cert-manager/blob/master/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/cert-manager/cert-manager/blob/master/LICENSE
- group: auth
  href: https://artifacts.apis.io/cert-manager/security/cert-manager-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cert-manager-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cert-manager.io
- group: docs
  title: ''
  type: Documentation
  url: https://cert-manager.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://cert-manager.io/docs/getting-started/
- group: docs
  title: ''
  type: Reference
  url: https://cert-manager.io/docs/reference/
- group: operate
  title: ''
  type: Community
  url: https://cert-manager.io/docs/contributing/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cert-manager
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/cert-manager/cert-manager
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/cert-manager/cert-manager/releases
- group: docs
  href: https://artifacts.apis.io/cert-manager/json-schema/cert-manager-certificate-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cert-manager-certificate-schema.json
- group: docs
  href: https://artifacts.apis.io/cert-manager/json-schema/cert-manager-issuer-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/cert-manager-issuer-schema.json
- group: design
  href: https://artifacts.apis.io/cert-manager/json-ld/cert-manager-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cert-manager-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/cert-manager/terms/cert-manager-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cert-manager-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/cert-manager/data-license/cert-manager-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cert-manager-data-license.yml
created: '2026-03-16'
description: cert-manager is a powerful and extensible X.509 certificate controller for Kubernetes and OpenShift workloads. It obtains certificates from a variety of issuers, including Let's Encrypt, HashiCorp Vault, and Venafi, and ensures certificates are valid and up-to-date, attempting to renew them before expiry. It supports certificate issuance for Ingress, Gateway API, and arbitrary workloads via Certificate resources.
finops:
- has_sources: false
  method: generated
  name: Cert-Manager Finops
  primary_unit: request
  service_category: API
  slug: cert-manager-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cert-manager.png
json_schemas:
- name: cert-manager Certificate
  property_count: 5
  slug: cert-manager-certificate
- name: cert-manager Issuer and ClusterIssuer
  property_count: 5
  slug: cert-manager-issuer
jsonld:
- class_count: 0
  name: Cert Manager Context
  property_count: 12
  slug: cert-manager-context
layout: provider
modified: '2026-04-23'
name: Cert-Manager
nav: Providers
network: true
overview: 'Cert-Manager is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Certificates, Cloud-Native, Graduated, Kubernetes, and Security.


  The Cert-Manager catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cert-Manager''s developer surface includes documentation, getting-started guide, changelog, and 19 more developer resources.'
plans:
- name: Cert-Manager Plans Pricing
  plan_count: 3
  slug: cert-manager-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Cert-Manager Rate Limits
  slug: cert-manager-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Cert-Manager — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: cert-manager-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: base
      contribution: 7.21
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 27.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.54
  coverage:
    artifact_dirs: 14
    catalog_earned: 61.3
    catalog_earned_first_party: 0.0
    catalog_gap: 53.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 27.0
    developer_ergonomics: 32.6
    discoverability: 62.5
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 100.0
  previous_composite: 34.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cert-manager/cert-manager-2026-06-20T174140.png
security:
- kind: domain-security
  name: Cert-Manager Domain Security
  slug: cert-manager-domain-security
  summary_line: TLSv1.3 · HSTS
slug: cert-manager
tags:
- Certificates
- Cloud-Native
- Graduated
- Kubernetes
- Security
- TLS
website: https://cert-manager.io
---
