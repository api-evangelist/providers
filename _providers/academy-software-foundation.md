---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 1
  name: Academy Software Foundation Agentic Access
  operation_count: 6
  slug: academy-software-foundation-agentic-access
  summary_line: 6 operations · 1 acting · 1 human-in-the-loop
api_count: 14
apis:
- description: OpenEXR is an open standard high-dynamic-range (HDR) image file format specification and reference implementation developed by Industrial Light and Magic. It is the industry standard for visual effect
  name: OpenEXR
  slug: openexr
- description: OpenVDB is an Academy Award-winning open source C++ library for efficient storage and manipulation of sparse volumetric data discretized on three-dimensional grids. It is the industry standard for vol
  name: OpenVDB
  slug: openvdb
- description: OpenColorIO (OCIO) is a complete color management solution geared towards motion picture production, enabling color transforms and image display to be handled in a consistent manner across many applic
  name: OpenColorIO
  slug: opencolorio
- description: OpenTimelineIO (OTIO) is an open source API and interchange format for editorial timeline information. It is designed to be more expressive than existing formats while still being easy to read and wri
  name: OpenTimelineIO
  slug: opentimelineio
- description: 'Open Shading Language (OSL) is a small but rich language for programmable shading in advanced renderers and other applications. It is ideal for describing materials, lights, displacement, and pattern '
  name: Open Shading Language
  slug: openshadinglanguage
- description: MaterialX is an open standard for the exchange of rich material and look-development content between applications and renderers. It provides a language for defining surface and volume shading patterns
  name: MaterialX
  slug: materialx
- description: OpenImageIO (OIIO) is a library for reading, writing, and processing images in a wide variety of file formats. It is used in visual effects and animation production pipelines for texture baking, image
  name: OpenImageIO
  slug: openimagedio
- description: OpenFX is an open standard API for visual effects plug-ins used in compositing and image processing applications. It defines how host applications and image processing plug-ins communicate, enabling i
  name: OpenFX
  slug: openfx
- description: OpenAPV is an open, royalty-free video codec specification designed for professional video production and post-production workflows. It is optimized for high-quality intermediate video formats used in
  name: OpenAPV
  slug: openapv
- description: OpenPBR is an open specification and reference implementation for a physically-based shading model. It defines a standard material definition language that can be used across different renderers to ac
  name: OpenPBR
  slug: openpbr
- baseURL: http://{opencue-gateway-host}:8448
  baseurl_source: declared
  description: Manage render host machines in the farm
  name: Academy Software Foundation Hosts API
  phrasing_intents:
  - id: listHosts
    intent: List render host machines
    question: Which render hosts are currently up in the OpenCue farm?
  phrasing_ops: 1
  slug: academy-software-foundation-hosts-api
- baseURL: http://{opencue-gateway-host}:8448
  baseurl_source: declared
  description: Manage render jobs submitted to the render farm
  name: Academy Software Foundation Jobs API
  phrasing_intents:
  - id: listJobs
    intent: List a show's render jobs
    question: Which render jobs are pending or running for a show?
  - id: getJob
    intent: Get a render job's details
    question: What are the details of one render job?
  - id: killJob
    intent: Kill a render job
    question: How do I stop a render job that's running or paused?
  phrasing_ops: 3
  slug: academy-software-foundation-jobs-api
- baseURL: http://{opencue-gateway-host}:8448
  baseurl_source: declared
  description: Manage layers within a render job
  name: Academy Software Foundation Layers API
  phrasing_intents:
  - id: listLayers
    intent: List layers of a render job
    question: Which layers make up a render job?
  phrasing_ops: 1
  slug: academy-software-foundation-layers-api
- baseURL: http://{opencue-gateway-host}:8448
  baseurl_source: declared
  description: Manage shows (productions) in OpenCue
  name: Academy Software Foundation Shows API
  phrasing_intents:
  - id: listShows
    intent: List active shows
    question: Which productions are registered in OpenCue?
  phrasing_ops: 1
  slug: academy-software-foundation-shows-api
artifact_total: 92
collections:
- collection_type: open
  name: Academy Software Foundation - OpenCue Hosts API
  slug: open-academy-software-foundation-hosts-api
- collection_type: open
  name: Academy Software Foundation - OpenCue Hosts Jobs API
  slug: open-academy-software-foundation-jobs-api
- collection_type: open
  name: Academy Software Foundation - OpenCue Hosts Layers API
  slug: open-academy-software-foundation-layers-api
- collection_type: open
  name: Academy Software Foundation - OpenCue Hosts Shows API
  slug: open-academy-software-foundation-shows-api
common:
- group: commercial
  href: https://artifacts.apis.io/academy-software-foundation/finops/academy-software-foundation-finops.yml
  title: ''
  type: FinOps
  url: finops/academy-software-foundation-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/AcademySoftwareFoundation/openexr/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/AcademySoftwareFoundation/openexr/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/AcademySoftwareFoundation/openexr/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/AcademySoftwareFoundation/openexr/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/AcademySoftwareFoundation/openexr/blob/main/CONTRIBUTING.md
- group: commercial
  title: BSD-3-Clause
  type: License
  url: https://github.com/AcademySoftwareFoundation/openexr/blob/main/LICENSE.md
- group: agent
  href: https://artifacts.apis.io/academy-software-foundation/agentic-access/academy-software-foundation-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/academy-software-foundation-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/academy-software-foundation/security/academy-software-foundation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/academy-software-foundation-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/academysoftwarefoundation
- group: company
  title: ''
  type: Website
  url: https://www.aswf.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.aswf.io/projects/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AcademySoftwareFoundation
- group: company
  title: ''
  type: Blog
  url: https://www.aswf.io/news/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.aswf.io/get-involved/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.linuxfoundation.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.linuxfoundation.org/privacy
- group: design
  href: https://artifacts.apis.io/academy-software-foundation/rules/academy-software-foundation-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/academy-software-foundation-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/academy-software-foundation/vocabulary/academy-software-foundation-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/academy-software-foundation-vocabulary.yaml
- group: build
  href: https://artifacts.apis.io/academy-software-foundation/packages/academy-software-foundation-packages.yml
  title: ''
  type: Packages
  url: packages/academy-software-foundation-packages.yml
- group: build
  href: https://artifacts.apis.io/academy-software-foundation/packages/academy-software-foundation-packages.yml
  title: ''
  type: SDKs
  url: packages/academy-software-foundation-packages.yml
- group: build
  href: https://artifacts.apis.io/academy-software-foundation/cli/academy-software-foundation-cli.yml
  title: ''
  type: CLI
  url: cli/academy-software-foundation-cli.yml
- group: agent
  href: https://artifacts.apis.io/academy-software-foundation/well-known/academy-software-foundation-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/academy-software-foundation-well-known.yml
- group: other
  href: https://artifacts.apis.io/academy-software-foundation/well-known/academy-software-foundation-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/academy-software-foundation-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/academy-software-foundation/llms/academy-software-foundation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/academy-software-foundation-llms.txt
- group: other
  href: https://artifacts.apis.io/academy-software-foundation/grpc/academy-software-foundation-grpc.yml
  title: ''
  type: Protobuf
  url: grpc/academy-software-foundation-grpc.yml
- group: design
  href: https://artifacts.apis.io/academy-software-foundation/conformance/academy-software-foundation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/academy-software-foundation-conformance.yml
- group: design
  href: https://artifacts.apis.io/academy-software-foundation/errors/academy-software-foundation-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/academy-software-foundation-problem-types.yml
- group: design
  href: https://artifacts.apis.io/academy-software-foundation/lifecycle/academy-software-foundation-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/academy-software-foundation-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/academy-software-foundation/lifecycle/academy-software-foundation-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/academy-software-foundation-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/academy-software-foundation/authentication/academy-software-foundation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/academy-software-foundation-authentication.yml
- group: design
  href: https://artifacts.apis.io/academy-software-foundation/conventions/academy-software-foundation-conventions.yml
  title: ''
  type: Conventions
  url: conventions/academy-software-foundation-conventions.yml
- group: operate
  href: https://artifacts.apis.io/academy-software-foundation/changelog/academy-software-foundation-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/academy-software-foundation-changelog.yml
- group: start
  href: https://artifacts.apis.io/academy-software-foundation/sandbox/academy-software-foundation-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/academy-software-foundation-sandbox.yml
- group: design
  href: https://artifacts.apis.io/academy-software-foundation/data-model/academy-software-foundation-data-model.yml
  title: ''
  type: DataModel
  url: data-model/academy-software-foundation-data-model.yml
- group: agent
  href: https://artifacts.apis.io/academy-software-foundation/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/academy-software-foundation/rate-limits/academy-software-foundation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/academy-software-foundation-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/academy-software-foundation/plans/academy-software-foundation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/academy-software-foundation-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/academy-software-foundation/security/academy-software-foundation-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/academy-software-foundation-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/academy-software-foundation/security/academy-software-foundation-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/academy-software-foundation-vulnerability-disclosure.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.opencue.io/docs/reference/rest-api-reference/
- group: operate
  title: ''
  type: Support
  url: https://www.aswf.io/get-involved/
- group: start
  title: ''
  type: SignUp
  url: https://www.aswf.io/join/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aswf.io/join/
- group: commercial
  href: https://artifacts.apis.io/academy-software-foundation/terms/academy-software-foundation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/academy-software-foundation-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/academy-software-foundation/data-license/academy-software-foundation-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/academy-software-foundation-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.aswf.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://aswf.io/.well-known/agent-skills/index.json
created: '2026-03-16'
description: The Academy Software Foundation (ASWF) is a Linux Foundation project that supports open source software development for the motion picture, visual effects, and animation industries. ASWF hosts a portfolio of production-proven open source projects including OpenEXR, OpenVDB, OpenColorIO, OpenTimelineIO, OpenShadingLanguage, MaterialX, and more. These projects form the backbone of modern film and media production pipelines worldwide.
examples:
- key_count: 6
  name: Academy Software Foundation Getjob Example
  slug: academy-software-foundation-getjob-example
- key_count: 6
  name: Academy Software Foundation Listhosts Example
  slug: academy-software-foundation-listhosts-example
- key_count: 6
  name: Academy Software Foundation Listjobs Example
  slug: academy-software-foundation-listjobs-example
- key_count: 6
  name: Academy Software Foundation Listlayers Example
  slug: academy-software-foundation-listlayers-example
- key_count: 6
  name: Academy Software Foundation Listshows Example
  slug: academy-software-foundation-listshows-example
- key_count: 9
  name: Opencue Host Example
  slug: opencue-host-example
- key_count: 1
  name: Opencue Host List Example
  slug: opencue-host-list-example
- key_count: 10
  name: Opencue Job Example
  slug: opencue-job-example
- key_count: 1
  name: Opencue Job List Example
  slug: opencue-job-list-example
- key_count: 9
  name: Opencue Layer Example
  slug: opencue-layer-example
- key_count: 1
  name: Opencue Layer List Example
  slug: opencue-layer-list-example
- key_count: 5
  name: Opencue Show Example
  slug: opencue-show-example
- key_count: 1
  name: Opencue Show List Example
  slug: opencue-show-list-example
features:
- description: All ASWF projects are governed by open, transparent processes under the Linux Foundation umbrella
  name: Open Source Governance
- description: Projects like OpenEXR, OpenVDB, and OpenColorIO are used in major film studios worldwide
  name: Production-Proven Projects
- description: ASWF provides a neutral forum where studios, vendors, and developers collaborate on shared technology challenges
  name: Vendor-Neutral Collaboration
- description: ASWF provides shared containerized build and test infrastructure via aswf-docker for consistent CI/CD across all projects
  name: CI/CD Infrastructure
- description: Dedicated working groups address cross-project topics such as CI, color interop, and language interoperability
  name: Working Groups
- description: ASWF projects define and maintain industry standards used across the global VFX and animation pipeline
  name: Standards Development
finops:
- has_sources: true
  method: derived
  name: Academy Software Foundation Finops
  primary_unit: membership
  service_category: ''
  slug: academy-software-foundation-finops
  template: false
image: /assets/icons/academy-software-foundation.png
integrations:
- description: Integrates with OpenColorIO, OpenEXR, and other ASWF standards via native plug-ins
  name: Autodesk Maya
- description: Uses OpenColorIO, OpenEXR, and OpenFX plug-ins extensively in compositing workflows
  name: The Foundry Nuke
- description: Deep integration with OpenVDB, OpenColorIO, and OpenEXR for VFX and simulation workflows
  name: SideFX Houdini
- description: Uses OpenEXR, OpenColorIO, OpenShadingLanguage, and OpenVDB for rendering and compositing
  name: Blender
- description: Works alongside ASWF standards as part of the broader VFX open source ecosystem
  name: Pixar USD
- description: Uses MaterialX and OpenColorIO for material interchange and color management
  name: NVIDIA Omniverse
json_schemas:
- name: ErrorResponse
  property_count: 2
  slug: academy-software-foundation-errorresponse
- name: HostList
  property_count: 1
  slug: academy-software-foundation-host-list
- name: Host
  property_count: 9
  slug: academy-software-foundation-host
- name: HostList
  property_count: 1
  slug: academy-software-foundation-hostlist
- name: Job
  property_count: 10
  slug: academy-software-foundation-job
- name: JobList
  property_count: 1
  slug: academy-software-foundation-joblist
- name: LayerList
  property_count: 1
  slug: academy-software-foundation-layer-list
- name: Layer
  property_count: 9
  slug: academy-software-foundation-layer
- name: LayerList
  property_count: 1
  slug: academy-software-foundation-layerlist
- name: ShowList
  property_count: 1
  slug: academy-software-foundation-show-list
- name: Show
  property_count: 5
  slug: academy-software-foundation-show
- name: ShowList
  property_count: 1
  slug: academy-software-foundation-showlist
- name: SuccessResponse
  property_count: 2
  slug: academy-software-foundation-successresponse
- name: HostList
  property_count: 1
  slug: opencue-host-list
- name: Host
  property_count: 9
  slug: opencue-host
- name: JobList
  property_count: 1
  slug: opencue-job-list
- name: Job
  property_count: 10
  slug: opencue-job
- name: LayerList
  property_count: 1
  slug: opencue-layer-list
- name: Layer
  property_count: 9
  slug: opencue-layer
- name: ShowList
  property_count: 1
  slug: opencue-show-list
- name: Show
  property_count: 5
  slug: opencue-show
json_structures:
- name: Academy Software Foundation Structure
  property_count: 0
  slug: academy-software-foundation-structure
- name: Opencue Host List Structure
  property_count: 1
  slug: opencue-host-list-structure
- name: Opencue Host Structure
  property_count: 9
  slug: opencue-host-structure
- name: Opencue Job List Structure
  property_count: 1
  slug: opencue-job-list-structure
- name: Opencue Job Structure
  property_count: 10
  slug: opencue-job-structure
- name: Opencue Layer List Structure
  property_count: 1
  slug: opencue-layer-list-structure
- name: Opencue Layer Structure
  property_count: 9
  slug: opencue-layer-structure
- name: Opencue Show List Structure
  property_count: 1
  slug: opencue-show-list-structure
- name: Opencue Show Structure
  property_count: 5
  slug: opencue-show-structure
jsonld:
- class_count: 5
  name: Academy Software Foundation Opencue Context
  property_count: 22
  slug: academy-software-foundation-opencue-context
layout: provider
modified: '2026-08-29'
name: Academy Software Foundation
nav: Providers
network: true
overview: 'Academy Software Foundation is listed with 14 APIs on the [APIs.io](https://apis.io/) network, including Hosts API, Jobs API, Layers API, and 11 more. Tagged areas include Animation, Color Management, Film, Linux Foundation, and Open Source.


  The Academy Software Foundation catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Academy Software Foundation''s developer surface includes documentation, engineering blog, getting-started guide, CLI, authentication, changelog, sandbox, and 41 more developer resources.'
plans:
- name: Academy Software Foundation Plans Pricing
  plan_count: 10
  slug: academy-software-foundation-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: Academy Software Foundation Rate Limits
  slug: academy-software-foundation-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Academy Software Foundation — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: academy-software-foundation-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Academy Software Foundation API Rules
  rule_count: 25
  severity_counts:
    error: 14
    hint: 0
    info: 3
    warn: 8
  slug: academy-software-foundation-spectral-rules
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: base
      contribution: 4.44
      facet: open_source
      score: 100.0
      weight: 0.1
    base: 55.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.25
  coverage:
    artifact_dirs: 41
    catalog_earned: 83.4
    catalog_earned_first_party: 20.0
    catalog_gap: 31.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 29.7
    developer_ergonomics: 71.5
    discoverability: 80.4
    operational_transparency: 54.8
  open_source:
    applies: true
    score: 100.0
  previous_composite: 62.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 5
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/academy-software-foundation/academy-software-foundation-2026-06-20T163501.png
security:
- kind: authentication
  name: Academy Software Foundation Authentication
  slug: academy-software-foundation-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Academy Software Foundation Domain Security
  slug: academy-software-foundation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Academy Software Foundation Vulnerability Disclosure
  slug: academy-software-foundation-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: discover-the-gateway-surface
  slug: academy-software-foundation-discover-the-gateway-surface
  url: https://artifacts.apis.io/academy-software-foundation/skills/academy-software-foundation-discover-the-gateway-surface.md
- name: manage-farm-capacity
  slug: academy-software-foundation-manage-farm-capacity
  url: https://artifacts.apis.io/academy-software-foundation/skills/academy-software-foundation-manage-farm-capacity.md
- name: triage-a-stuck-render-job
  slug: academy-software-foundation-triage-a-stuck-render-job
  url: https://artifacts.apis.io/academy-software-foundation/skills/academy-software-foundation-triage-a-stuck-render-job.md
slug: academy-software-foundation
tags:
- Animation
- Color Management
- Film
- Linux Foundation
- Open Source
- Rendering
- Standards
- Visual Effects
- VFX
use_cases:
- description: OpenEXR, OpenVDB, OpenColorIO, and OSL form the core of visual effects production pipelines at major studios
  name: VFX Production Pipeline
- description: OpenCue enables studios to build and operate large-scale distributed render farms for animation and VFX
  name: Render Farm Management
- description: OpenColorIO provides consistent color transforms across all DCC tools in a studio pipeline
  name: Color Pipeline Standardization
- description: OpenTimelineIO enables timeline data exchange between editing applications like Avid, Premiere, and DaVinci Resolve
  name: Editorial Interchange
- description: MaterialX and OpenPBR enable look development assets to be transferred between different render engines
  name: Material Interchange
- description: OpenEXR provides a universal HDR image format for compositing, rendering output, and archiving
  name: Image Format Standardization
website: https://www.aswf.io/
---
