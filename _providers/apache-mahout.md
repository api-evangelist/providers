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
api_count: 2
apis:
- description: Qumat is a unified Python API for building and executing quantum circuits across multiple quantum computing backends including Qiskit, Cirq, and Amazon Braket. It provides a hardware-agnostic interfac
  name: Qumat
  slug: qumat
- description: 'Mahout Samsara is a distributed linear algebra DSL in Scala for building machine learning algorithms on Apache Spark. It provides matrix decompositions, collaborative filtering, clustering, and other '
  name: Apache Mahout Samsara
  slug: apache-mahout-samsara
artifact_total: 23
common:
- group: commercial
  href: https://artifacts.apis.io/apache-mahout/plans/apache-mahout-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apache-mahout-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apache-mahout/rate-limits/apache-mahout-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apache-mahout-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apache-mahout/finops/apache-mahout-finops.yml
  title: ''
  type: FinOps
  url: finops/apache-mahout-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apache.org/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/apache/mahout/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/apache/mahout/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/apache/.github/blob/main/.github/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/apache/mahout/blob/main/CONTRIBUTING.md
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/apache/mahout/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/apache-mahout/security/apache-mahout-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apache-mahout-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apache-mahout/security/apache-mahout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apache-mahout-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://mahout.apache.org/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apache
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/apache/mahout
- group: operate
  title: ''
  type: IssueTracker
  url: https://issues.apache.org/jira/browse/MAHOUT
- group: other
  title: ''
  type: MailingList
  url: https://mahout.apache.org/docs/community/mailing-lists
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apache.org/licenses/LICENSE-2.0
- group: company
  title: ''
  type: Blog
  url: https://mahout.apache.org/blog/atom.xml
- group: commercial
  href: https://artifacts.apis.io/apache-mahout/data-license/apache-mahout-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apache-mahout-data-license.yml
created: '2026-03-16'
description: Apache Mahout is an open-source framework for building scalable machine learning applications. The project has evolved to include Qumat, a unified Python API for building quantum circuits that runs across multiple quantum backends including Qiskit, Cirq, and Amazon Braket, along with QDP for GPU-accelerated classical-to-quantum data encoding.
features:
- description: Qumat provides a unified API that runs the same quantum circuit code on Qiskit, Cirq, and Amazon Braket backends without modification.
  name: Hardware-Agnostic Quantum API
- description: Complete library of single-qubit gates (H, X, Y, Z, T, Rx, Ry, Rz, U) and multi-qubit gates (CNOT, Toffoli, SWAP, CSWAP).
  name: Quantum Gate Operations
- description: Support for symbolic parameters in rotation gates for variational quantum algorithms and quantum machine learning.
  name: Parameterized Quantum Circuits
- description: QDP provides zero-copy tensor transfer for encoding classical data into quantum states with GPU acceleration.
  name: GPU-Accelerated Data Encoding
- description: Samsara DSL enables large-scale matrix operations distributed across Apache Spark clusters.
  name: Distributed Linear Algebra
- description: Distributed recommendation algorithms including ALS-based collaborative filtering for large-scale datasets.
  name: Collaborative Filtering
- description: Distributed K-Means, fuzzy K-Means, and spectral clustering algorithms running on Spark.
  name: Clustering
- description: Distributed SVD, PCA, and random projection methods for large-scale feature reduction.
  name: Dimensionality Reduction
finops:
- has_sources: false
  method: generated
  name: Apache Mahout Finops
  primary_unit: request
  service_category: API
  slug: apache-mahout-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/apache-mahout.png
integrations:
- description: IBM Qiskit quantum computing framework as a Qumat execution backend for IBM quantum hardware and simulators.
  name: Qiskit
- description: Google Cirq quantum computing framework as a Qumat execution backend for Google quantum hardware.
  name: Cirq
- description: AWS Braket quantum computing service as a Qumat execution backend for cloud quantum hardware.
  name: Amazon Braket
- description: Primary distributed computing backend for Mahout Samsara linear algebra and machine learning algorithms.
  name: Apache Spark
layout: provider
modified: '2026-04-19'
name: Apache Mahout
nav: Providers
network: true
overview: 'Apache Mahout is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Distributed Computing, Machine Learning, Python, Quantum Computing, and Scala.


  Apache Mahout''s developer surface includes developer portal, engineering blog, and 17 more developer resources.'
plans:
- name: Apache Mahout Plans Pricing
  plan_count: 3
  slug: apache-mahout-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Apache Mahout Rate Limits
  slug: apache-mahout-rate-limits
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.42
      facet: regulatory
      mean: 15.1
      score: 17.9
      weight: 0.15
    - against: base
      contribution: 4.19
      facet: open_source
      score: 65.0
      weight: 0.1
    base: 23.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.67
  coverage:
    artifact_dirs: 10
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 57.1
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 65.0
  previous_composite: 27.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apache-mahout/apache-mahout-2026-06-20T172120.png
security:
- kind: domain-security
  name: Apache Mahout Domain Security
  slug: apache-mahout-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apache Mahout Vulnerability Disclosure
  slug: apache-mahout-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apache-mahout
tags:
- Distributed Computing
- Machine Learning
- Python
- Quantum Computing
- Scala
use_cases:
- description: Build variational quantum algorithms and quantum neural networks using parameterized circuits via the Qumat API.
  name: Quantum Machine Learning
- description: Prototype and test quantum algorithms across different hardware backends without rewriting circuit code.
  name: Quantum Algorithm Research
- description: Build distributed recommendation systems processing billions of user-item interactions using Mahout on Spark.
  name: Large-Scale Recommendation
- description: Cluster large datasets using distributed K-Means and other algorithms running on Apache Spark.
  name: Distributed Clustering
website: https://www.apache.org/
---
