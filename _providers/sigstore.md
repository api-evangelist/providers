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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 22.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Sigstore Agentic Access
  operation_count: 11
  slug: sigstore-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 2
apis:
- description: Cosign is the Sigstore tool for signing and verifying container images and other OCI artifacts. It enables keyless signing using OIDC identity, hardware token signing, and policy enforcement for conta
  name: Cosign
  slug: cosign
- baseURL: https://rekor.sigstore.dev
  baseurl_source: declared
  description: The CA API from Sigstore — 3 operation(s) for ca.
  name: Sigstore CA API
  slug: sigstore-ca-api
- baseURL: https://rekor.sigstore.dev
  baseurl_source: declared
  description: The entries API from Sigstore — 3 operation(s) for entries.
  name: Sigstore Entries API
  slug: sigstore-entries-api
- baseURL: https://rekor.sigstore.dev
  baseurl_source: declared
  description: The index API from Sigstore — 1 operation(s) for index.
  name: Sigstore Index API
  slug: sigstore-index-api
- baseURL: https://rekor.sigstore.dev
  baseurl_source: declared
  description: The pubkey API from Sigstore — 1 operation(s) for pubkey.
  name: Sigstore Pubkey API
  slug: sigstore-pubkey-api
- baseURL: https://rekor.sigstore.dev
  baseurl_source: declared
  description: The tlog API from Sigstore — 2 operation(s) for tlog.
  name: Sigstore Tlog API
  slug: sigstore-tlog-api
artifact_total: 26
collections:
- collection_type: open
  name: Fulcio
  slug: open-fulcio
- collection_type: open
  name: Fulcio CA API
  slug: open-sigstore-ca-api
- collection_type: open
  name: Fulcio CA entries API
  slug: open-sigstore-entries-api
- collection_type: open
  name: Fulcio CA index API
  slug: open-sigstore-index-api
- collection_type: open
  name: Fulcio CA pubkey API
  slug: open-sigstore-pubkey-api
- collection_type: open
  name: Fulcio CA tlog API
  slug: open-sigstore-tlog-api
common:
- group: commercial
  href: https://artifacts.apis.io/sigstore/plans/sigstore-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sigstore-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sigstore/rate-limits/sigstore-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sigstore-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sigstore/finops/sigstore-finops.yml
  title: ''
  type: FinOps
  url: finops/sigstore-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/sigstore/cosign/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/sigstore/cosign/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/sigstore/cosign/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/sigstore/cosign/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/sigstore/cosign/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/sigstore/agentic-access/sigstore-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sigstore-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sigstore/security/sigstore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sigstore-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sigstore
- group: company
  title: ''
  type: Website
  url: https://www.sigstore.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sigstore.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sigstore.dev/quickstart/quickstart-cosign/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sigstore
- group: company
  title: ''
  type: Blog
  url: https://blog.sigstore.dev/
- group: operate
  title: ''
  type: Community
  url: https://sigstore.dev/community/
- group: other
  title: ''
  type: Policy Controller
  url: https://docs.sigstore.dev/policy-controller/overview/
- group: auth
  title: ''
  type: Security
  url: https://docs.sigstore.dev/about/security/
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/sigstore/refs/heads/main/vocabulary/sigstore-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/sigstore/data-license/sigstore-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sigstore-data-license.yml
created: '2026-03-26'
description: Sigstore is a set of free-to-use open source tools for signing, verifying, and protecting software supply chain artifacts. It provides a transparent and auditable signing infrastructure that eliminates the need for managing signing keys, making software supply chain security more accessible. The Sigstore ecosystem includes Cosign for artifact signing, Fulcio as the certificate authority, and Rekor as the cryptographically secure transparency log.
examples:
- key_count: 3
  name: Sigstore Create Log Entry Example
  slug: sigstore-create-log-entry-example
- key_count: 3
  name: Sigstore Get Signing Cert Example
  slug: sigstore-get-signing-cert-example
- key_count: 3
  name: Sigstore Search Log Index Example
  slug: sigstore-search-log-index-example
finops:
- has_sources: true
  method: generated
  name: Sigstore Finops
  primary_unit: ''
  service_category: Software Supply Chain Security
  slug: sigstore-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sigstore.png
json_schemas:
- name: Sigstore Fulcio Signing Certificate
  property_count: 2
  slug: sigstore-certificate
- name: Sigstore Rekor Log Entry
  property_count: 6
  slug: sigstore-log-entry
json_structures:
- name: Sigstore Log Entry Structure
  property_count: 0
  slug: sigstore-log-entry-structure
jsonld:
- class_count: 30
  name: Sigstore Context
  property_count: 2
  slug: sigstore-context
layout: provider
modified: '2026-05-19'
name: Sigstore
nav: Providers
network: true
overview: 'Sigstore publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including CA API, Entries API, Index API, and 3 more. Tagged areas include Certificate Authority, Code Signing, Containers, Cryptography, and Open Source.


  The Sigstore catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Sigstore''s developer surface includes documentation, getting-started guide, engineering blog, and 18 more developer resources.'
plans:
- name: Sigstore Plans Pricing
  plan_count: 1
  slug: sigstore-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: Sigstore Rate Limits
  slug: sigstore-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sigstore — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: sigstore-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Sigstore API Rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: sigstore-rules
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: base
      contribution: 3.31
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.22
  coverage:
    artifact_dirs: 20
    catalog_earned: 48.5
    catalog_earned_first_party: 0.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 53.3
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 33.3
  open_source:
    applies: true
    score: 65.0
  previous_composite: 34.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 80.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sigstore/sigstore-2026-06-20T193917.png
security:
- kind: domain-security
  name: Sigstore Domain Security
  slug: sigstore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sigstore
tags:
- Certificate Authority
- Code Signing
- Containers
- Cryptography
- Open Source
- PKI
- Security
- Software Supply Chain
- Transparency Log
website: https://www.sigstore.dev/
---
