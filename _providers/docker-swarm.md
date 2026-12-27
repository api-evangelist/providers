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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 62
  human_in_the_loop: 4
  name: Docker Agentic Access
  operation_count: 108
  slug: docker-swarm-agentic-access
  summary_line: 108 operations · 62 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://docs.docker.com
  baseurl_source: declared
  description: Configs are application configurations that can be used by services. Swarm mode must be enabled for these endpoints to work.
  name: Docker Config API
  slug: docker-swarm-config-api
- baseURL: https://docs.docker.com
  baseurl_source: declared
  description: Create and manage containers.
  name: Docker Container API
  slug: docker-swarm-container-api
- baseURL: https://docs.docker.com
  baseurl_source: declared
  description: The Distribution API from Docker, for distribution.
  name: Docker Distribution API
  slug: docker-swarm-distribution-api
- baseURL: https://docs.docker.com
  baseurl_source: declared
  description: Run new commands inside running containers. Refer to the [command-line reference](https://docs.docker.com/engine/reference/commandline/exec/) for more information. To exec a command in a container, yo
  name: Docker Exec API
  slug: docker-swarm-exec-api
- baseURL: https://docs.docker.com
  baseurl_source: declared
  description: The Image API from Docker, for image.
  name: Docker Image API
  slug: docker-swarm-image-api
- baseURL: https://docs.docker.com
  baseurl_source: declared
  description: Networks are user-defined networks that containers can be attached to. See the [networking documentation](https://docs.docker.com/network/) for more information.
  name: Docker Network API
  slug: docker-swarm-network-api
- baseURL: https://docs.docker.com
  baseurl_source: declared
  description: Nodes are instances of the Engine participating in a swarm. Swarm mode must be enabled for these endpoints to work.
  name: Docker Node API
  slug: docker-swarm-node-api
- baseURL: https://docs.docker.com
  baseurl_source: declared
  description: The Plugin API from Docker, for plugin.
  name: Docker Plugin API
  slug: docker-swarm-plugin-api
- baseURL: https://docs.docker.com
  baseurl_source: declared
  description: Secrets are sensitive data that can be used by services. Swarm mode must be enabled for these endpoints to work.
  name: Docker Secret API
  slug: docker-swarm-secret-api
- baseURL: https://docs.docker.com
  baseurl_source: declared
  description: Services are the definitions of tasks to run on a swarm. Swarm mode must be enabled for these endpoints to work.
  name: Docker Service API
  slug: docker-swarm-service-api
- baseURL: https://docs.docker.com
  baseurl_source: declared
  description: The Session API from Docker, for session.
  name: Docker Session API
  slug: docker-swarm-session-api
- baseURL: https://docs.docker.com
  baseurl_source: declared
  description: Engines can be clustered together in a swarm. Refer to the [swarm mode documentation](https://docs.docker.com/engine/swarm/) for more information.
  name: Docker Swarm API
  slug: docker-swarm-swarm-api
- baseURL: https://docs.docker.com
  baseurl_source: declared
  description: The System API from Docker, for system.
  name: Docker System API
  slug: docker-swarm-system-api
- baseURL: https://docs.docker.com
  baseurl_source: declared
  description: A task is a container running on a swarm. It is the atomic scheduling unit of swarm. Swarm mode must be enabled for these endpoints to work.
  name: Docker Task API
  slug: docker-swarm-task-api
- baseURL: https://docs.docker.com
  baseurl_source: declared
  description: Create and manage persistent storage that can be attached to containers.
  name: Docker Volume API
  slug: docker-swarm-volume-api
artifact_total: 28
common:
- group: agent
  href: https://artifacts.apis.io/docker-swarm/agentic-access/docker-swarm-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/docker-swarm-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/docker-swarm/plans/docker-swarm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/docker-swarm-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/docker-swarm/rules/docker-swarm-rules.yml
  title: ''
  type: Spectral
  url: rules/docker-swarm-rules.yml
- group: design
  href: https://artifacts.apis.io/docker-swarm/json-ld/docker-swarm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/docker-swarm-context.jsonld
- group: design
  href: https://artifacts.apis.io/docker-swarm/vocabulary/docker-swarm-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/docker-swarm-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/docker-swarm/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/docker-swarm/data-model/docker-swarm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/docker-swarm-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.docker.com/trust/vulnerability-disclosure-policy/
- group: design
  href: https://artifacts.apis.io/docker-swarm/errors/docker-swarm-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/docker-swarm-problem-types.yml
- group: design
  href: https://artifacts.apis.io/docker-swarm/conformance/docker-swarm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/docker-swarm-conformance.yml
- group: agent
  href: https://artifacts.apis.io/docker-swarm/llms/docker-swarm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/docker-swarm-llms.txt
- group: auth
  href: https://artifacts.apis.io/docker-swarm/well-known/docker-swarm-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/docker-swarm-security.txt
- group: agent
  href: https://artifacts.apis.io/docker-swarm/well-known/docker-swarm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/docker-swarm-well-known.yml
- group: other
  href: https://artifacts.apis.io/docker-swarm/hosts/docker-swarm-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/docker-swarm-hosts.yml
- group: other
  href: https://artifacts.apis.io/docker-swarm/vendors/docker-swarm-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/docker-swarm-vendors.yml
- group: build
  href: https://artifacts.apis.io/docker-swarm/packages/docker-swarm-packages.yml
  title: ''
  type: SDKs
  url: packages/docker-swarm-packages.yml
- group: build
  href: https://artifacts.apis.io/docker-swarm/packages/docker-swarm-packages.yml
  title: ''
  type: Packages
  url: packages/docker-swarm-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.docker.com/trust/
- group: operate
  title: ''
  type: Support
  url: https://www.docker.com/support/
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/docker/roadmap/projects/1
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.docker.com/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.docker.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.docker.com/company/newsroom/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/docker
- group: start
  title: ''
  type: GettingStarted
  url: https://www.docker.com/get-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.docker.com/developers/sdk/
- group: company
  title: ''
  type: Blog
  url: https://www.docker.com/blog/
- group: auth
  href: https://artifacts.apis.io/docker-swarm/security/docker-swarm-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/docker-swarm-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/docker-swarm/security/docker-swarm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/docker-swarm-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.docker.com/engine/swarm/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.docker.com/llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.docker.com
created: '2025-01-01'
description: Docker provides a native clustering and orchestration solution for Docker containers, turning a pool of Docker hosts into a single virtual host. Docker Swarm enables deploying applications across multiple machines, offering high availability, load balancing, declarative service models, multi-host networking, and secure defaults for containerized workloads. It integrates tightly with the Docker Engine, allowing users to manage clusters without additional orchestration software, and supports scaling, rolling updates, and service discovery.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/docker-swarm.png
json_schemas:
- name: ContainerInspectResponse
  property_count: 27
  slug: docker-swarm-container-inspect-response
- name: ContainerSummary
  property_count: 17
  slug: docker-swarm-container-summary
- name: HostConfig
  property_count: 70
  slug: docker-swarm-host-config
- name: ImageInspect
  property_count: 18
  slug: docker-swarm-image-inspect
- name: Resources
  property_count: 30
  slug: docker-swarm-resources
- name: SystemInfo
  property_count: 62
  slug: docker-swarm-system-info
jsonld:
- class_count: 120
  name: Docker Swarm Context
  property_count: 387
  slug: docker-swarm-context
layout: provider
modified: '2026-04-28'
name: Docker
nav: Providers
network: true
overview: 'Docker publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Config API, Container API, Distribution API, and 12 more. Tagged areas include Clustering, Container Orchestration, DevOps, Docker, and Containers.


  The Docker catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Docker''s developer surface includes support, pricing, getting-started guide, engineering blog, documentation, and 27 more developer resources.'
plans:
- name: Docker Plans Pricing
  plan_count: 8
  slug: docker-swarm-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Docker API Rules
  rule_count: 44
  severity_counts:
    error: 30
    hint: 0
    info: 2
    warn: 12
  slug: docker-swarm-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 49.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.49
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 66.4
    developer_ergonomics: 45.9
    discoverability: 85.7
    operational_transparency: 19.0
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/docker-swarm/docker-swarm-2026-06-20T180106.png
security:
- kind: domain-security
  name: Docker Domain Security
  slug: docker-swarm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Docker Vulnerability Disclosure
  slug: docker-swarm-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: docker-swarm-network-create-and-connect
  slug: docker-swarm-network-create-and-connect
  url: https://artifacts.apis.io/docker-swarm/skills/docker-swarm-network-create-and-connect.md
slug: docker-swarm
tags:
- Clustering
- Container Orchestration
- DevOps
- Docker
- Containers
- Sandbox
- AI Governance
- Hardened Images
- Developer Tools
website: https://www.docker.com
---
