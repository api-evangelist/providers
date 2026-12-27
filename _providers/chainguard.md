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
    agent_skills: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Chainguard API v2 is the current REST API for the Chainguard platform. Endpoints cover Identity and Access Management (IAM), image registry operations, and vulnerability data under /iam/v2beta1/, /reg
  name: Chainguard API v2
  slug: api-v2
- description: Chainguard API v1 is the legacy REST API for the Chainguard platform, covering the same broad surface as v2 (IAM, registry, vulnerabilities) and remaining available for existing integrations while cus
  name: Chainguard API v1
  slug: api-v1
- description: The unified Chainguard API specification combines API v1 and v2 definitions in a single reference, useful for tool builders and readers who need a consolidated view of the platform surface.
  name: Chainguard Unified API Spec
  slug: unified-api-spec
- description: chainctl is the official command-line interface for the Chainguard platform. It provides commands for authentication, IAM, image management, registry operations, event subscriptions, packages, librari
  name: Chainguard chainctl CLI
  slug: chainctl
- description: The chainguard-dev/chainguard Terraform provider lets platform engineers provision and manage Chainguard resources (organizations, groups, identities, roles, subscriptions, and more) as infrastructure
  name: Chainguard Terraform Provider
  slug: terraform-provider
- description: cgr.dev is the OCI-compliant distribution endpoint for Chainguard Images. Standard OCI and Docker tooling (docker pull, cosign verify, oras, crane, etc.) can authenticate with a pull token or IAM cred
  name: Chainguard Images Registry (cgr.dev)
  slug: images-registry
artifact_total: 73
common:
- group: commercial
  href: https://artifacts.apis.io/chainguard/plans/chainguard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chainguard-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/chainguard/rate-limits/chainguard-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chainguard-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chainguard/finops/chainguard-finops.yml
  title: ''
  type: FinOps
  url: finops/chainguard-finops.yml
- group: auth
  href: https://artifacts.apis.io/chainguard/security/chainguard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chainguard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.chainguard.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://edu.chainguard.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://edu.chainguard.dev/chainguard/api/
- group: learn
  title: ''
  type: Academy
  url: https://edu.chainguard.dev/
- group: company
  title: ''
  type: Blog
  url: https://www.chainguard.dev/unchained
- group: build
  title: ''
  type: GitHub
  url: https://github.com/chainguard-dev
- group: commercial
  title: ''
  type: Pricing
  url: https://www.chainguard.dev/pricing
- group: start
  title: ''
  type: Signup
  url: https://console.chainguard.dev/
- group: start
  title: ''
  type: Console
  url: https://console.chainguard.dev/
- group: operate
  title: ''
  type: Contact
  url: https://www.chainguard.dev/contact
- group: company
  title: ''
  type: Careers
  url: https://www.chainguard.dev/careers
- group: auth
  title: ''
  type: Security
  url: https://www.chainguard.dev/trust
- group: operate
  title: ''
  type: StatusPage
  url: https://status.chainguard.dev/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chainguard.dev/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chainguard.dev/legal/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/chainguard_dev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/chainguard/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@chainguard_dev
- group: other
  title: Products
  type: Products
  url: ''
- group: build
  title: ''
  type: Integrations
  url: https://www.chainguard.dev/partners
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://www.chainguard.dev/unchained/introducing-chainguard-agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/chainguard-dev/cg-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/chainguard-dev/chainguard-cursor-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.chainguard.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://chainguard.dev/.well-known/agent-skills/index.json
created: '2026-03-26'
description: Chainguard builds, secures, and maintains a catalog of hardened, minimal container images and software supply chain security tools. Its flagship Chainguard Images rebuild open source software from source daily on a zero-known-CVE promise, signed with Sigstore, and distributed through the cgr.dev registry. The Chainguard platform exposes REST APIs, a command- line tool (chainctl), a Terraform provider, and an SDK for managing organizations, IAM, image repositories, registries, vulnerabilities, and event subscriptions. Chainguard Libraries extends the model to language ecosystems (Java, Python, Go, Node.js).
features:
- name: Hardened Images
- name: Minimal Images
- name: Distroless
- name: Zero-Known-CVE
- name: SBOMs
- name: SLSA Attestations
- name: Sigstore Signatures
- name: Cosign Verification
- name: Daily Rebuilds
- name: Wolfi OS Base
- name: OCI Registry
- name: IAM
- name: RBAC
- name: Audit Logs
- name: Event Subscriptions
- name: Vulnerability Feed
- name: Custom Assembly
- name: FIPS Images
- name: STIG Hardening
- name: Libraries for Java
- name: Libraries for Python
- name: Libraries for Go
- name: Libraries for Node.js
- name: Terraform Provider
- name: CLI (chainctl)
- name: REST API
finops:
- has_sources: false
  method: generated
  name: Chainguard Finops
  primary_unit: request
  service_category: API
  slug: chainguard-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/chainguard.png
integrations:
- name: Kubernetes
- name: Docker
- name: OCI
- name: Sigstore
- name: Cosign
- name: SLSA
- name: Terraform
- name: GitHub Actions
- name: GitLab CI
- name: Jenkins
- name: Argo CD
- name: Tekton
- name: Harbor
- name: Quay
- name: Amazon ECR
- name: Google Artifact Registry
- name: Azure Container Registry
- name: Snyk
- name: Prisma Cloud
- name: Wiz
- name: Trivy
- name: Grype
- name: Syft
- name: AWS
- name: Google Cloud
- name: Azure
layout: provider
modified: '2026-05-19'
name: Chainguard
nav: Providers
network: true
overview: 'Chainguard is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud-Native, Container Images, Containers, DevSecOps, and Kubernetes.


  Chainguard''s developer surface includes documentation, academy / training, engineering blog, GitHub presence, pricing, signup flow, developer console, and 21 more developer resources.'
plans:
- name: Chainguard Plans Pricing
  plan_count: 3
  slug: chainguard-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 5
  name: Chainguard Rate Limits
  slug: chainguard-rate-limits
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 22.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.81
  coverage:
    artifact_dirs: 10
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 38.8
    discoverability: 69.6
    operational_transparency: 23.8
  previous_composite: 22.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chainguard/chainguard-2026-06-20T174155.png
security:
- kind: domain-security
  name: Chainguard Domain Security
  slug: chainguard-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: chainguard
tags:
- Cloud-Native
- Container Images
- Containers
- DevSecOps
- Kubernetes
- Registry
- Security
- Software Supply Chain
- Vulnerability Management
use_cases:
- name: Software Supply Chain Security
- name: Container Hardening
- name: CVE Remediation
- name: Compliance (FedRAMP, FIPS, PCI, HIPAA)
- name: Open Source Dependency Security
- name: Secure Base Images
- name: Air-Gapped Distribution
- name: Kubernetes Workload Security
- name: CI/CD Integration
- name: Image Signing and Verification
- name: Vulnerability Scanning Reduction
website: https://www.chainguard.dev/
---
